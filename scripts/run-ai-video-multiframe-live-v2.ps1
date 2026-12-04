[CmdletBinding()]
param(
    [ValidateSet('Fake','Live')][string]$Mode = 'Fake',
    [ValidateSet('success','partial-f1','partial-f2','partial-f3','partial-two','all-empty','malformed',
        'timeout','rate-limit','auth','invalid-usage','replay-partial','replay-first')][string]$Scenario = 'success',
    [string]$OwnerApproval,
    [switch]$VerifyLiveReceipts
)

function Get-V2Sha256([string]$Path) {
    (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
}

function Save-V2NewJson([string]$Path, $Value) {
    $bytes = [Text.Encoding]::UTF8.GetBytes(($Value | ConvertTo-Json -Depth 20))
    $stream = [IO.File]::Open($Path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
    try { $stream.Write($bytes, 0, $bytes.Length); $stream.Flush($true) }
    finally { $stream.Dispose() }
}

function Assert-V2LaunchMode([string]$Mode, [string]$Scenario, [string]$OwnerApproval, [switch]$VerifyLiveReceipts) {
    if ($Mode -notin 'Fake','Live') { throw 'Unsupported v2 launcher mode' }
    if ($VerifyLiveReceipts -and $Mode -ne 'Fake') { throw 'Receipt verification rehearsal requires fake mode' }
    if ($Mode -eq 'Live' -and (-not $OwnerApproval -or $Scenario -ne 'success')) { throw 'Separate v2 Owner approval is required for live' }
    if ($Mode -eq 'Fake' -and $OwnerApproval) { throw 'Rehearsal must not receive live approval' }
}

function Assert-V2OwnerApproval($Approval, [System.Collections.IDictionary]$ArtifactHashes) {
    $required = [ordered]@{
        status = 'OWNER_APPROVED_CONTROLLED_LIVE_V2'
        window_kind = 'groq-video-multiframe-live-v2'
        api_budget_usd = '0'
        owner_approved = $true; free_tier_confirmed = $true; model_access_confirmed = $true
        quota_confirmed = $true; no_concurrent_usage_confirmed = $true
        model_vision = 'qwen/qwen3.8-27b'; model_synthesis = 'openai/gpt-oss-120b'
        max_vision_requests = 3; max_synthesis_requests = 1; min_spacing_seconds = 61
        max_reserved_tokens = 18944; runtime_tpm = 6000
    }
    foreach ($name in 'fixture_sha256','guard_sha256','runner_sha256','launcher_sha256','input_sha256') {
        if ($ArtifactHashes[$name] -cnotmatch '^[a-f0-9]{64}$') { throw 'V2 artifact hash missing' }
        $required[$name] = $ArtifactHashes[$name]
    }
    $minima = @{
        vision_daily_tokens = 13824; synthesis_daily_tokens = 5120
        shared_daily_tokens = 18944; shared_daily_requests = 4
        vision_minute_tokens = 4608; synthesis_minute_tokens = 5120
    }
    $fields = @($Approval.PSObject.Properties.Name)
    if ($fields.Count -ne ($required.Count + $minima.Count)) { throw 'V2 Owner approval fields mismatch' }
    foreach ($key in $required.Keys) {
        $value = $Approval.$key
        if ($value -isnot ($required[$key].GetType()) -and
            -not ($required[$key] -is [int] -and $value -is [long])) { throw "V2 Owner approval type mismatch: $key" }
        if ($value -cne $required[$key]) { throw "V2 Owner approval mismatch: $key" }
    }
    foreach ($key in $minima.Keys) {
        $value = $Approval.$key
        if (($value -isnot [int] -and $value -isnot [long]) -or $value -lt $minima[$key]) {
            throw "V2 Owner quota confirmation insufficient: $key"
        }
    }
}

function Assert-V2Receipt($Result, [string]$RunId, [string]$Mode, [string]$Scenario) {
    foreach ($value in $Result.runtime_tpm,$Result.guard.reserved_tokens,$Result.guard.attempt_count) {
        if ($value -isnot [int] -and $value -isnot [long]) { throw 'V2 receipt counters must be integers' }
    }
    $slots = ($Result.guard.attempts.slot -join ',')
    $states = ($Result.guard.attempts.outcome -join ',')
    $full = $slots -ceq 'F1,F2,F3,text' -and $Result.guard.reserved_tokens -eq 18944 -and $Result.guard.attempt_count -eq 4
    if ($Result.window_kind -cne 'groq-video-multiframe-live-v2' -or $Result.run_id -cne $RunId -or
        $Result.mode -cne $Mode -or $Result.scenario -cne $Scenario -or $Result.runtime_tpm -ne 6000 -or
        @($Result.guard.attempts).Count -ne $Result.guard.attempt_count) {
        throw 'Unexpected v2 receipt identity'
    }
    foreach ($value in $Result.real_provider_requests,$Result.fake_dispatch_count) {
        if ($value -isnot [int] -and $value -isnot [long]) { throw 'V2 receipt dispatch counts must be integers' }
    }
    if ($Mode -ceq 'live') {
        if (-not $full -or $Result.status -cnotin @('PASS','PARTIAL')) { throw 'Live acceptance criteria were not met' }
        return
    }
    if ($Result.egress_isolated -isnot [bool] -or -not $Result.egress_isolated -or
        $Result.real_provider_requests -ne 0 -or $Result.fake_dispatch_count -ne $Result.guard.attempt_count) {
        throw 'Keyless rehearsal receipt did not establish isolated transport'
    }
    $valid = switch -CaseSensitive ($Scenario) {
        'success' { $full -and $Result.status -ceq 'PASS' -and $states -ceq 'observations,observations,observations,synthesis' }
        { $_ -in 'all-empty','malformed' } {
            $expected = if ($Scenario -ceq 'all-empty') { 'no_evidence,no_evidence,no_evidence' } else { 'content_error,content_error,content_error' }
            $outcome = if ($Scenario -ceq 'all-empty') { 'NO_EVIDENCE' } else { 'EXPECTED_STOP' }
            $slots -ceq 'F1,F2,F3' -and $Result.guard.attempt_count -eq 3 -and $Result.guard.reserved_tokens -eq 13824 -and
                $Result.status -ceq $outcome -and $states -ceq $expected
        }
        { $_ -in 'timeout','rate-limit','auth','invalid-usage' } {
            $slots -ceq 'F1' -and $Result.guard.attempt_count -eq 1 -and $Result.guard.reserved_tokens -eq 4608 -and
                $Result.status -ceq 'EXPECTED_STOP' -and $states -ceq 'terminal_error'
        }
        default { $full -and $Result.status -ceq 'PARTIAL' }
    }
    if (-not $valid) { throw 'Unexpected v2 rehearsal outcome or reservation' }
}

function Invoke-V2Acceptance {
    $ErrorActionPreference = 'Stop'
    Assert-V2LaunchMode $Mode $Scenario $OwnerApproval -VerifyLiveReceipts:$VerifyLiveReceipts
    $isLive = $Mode -eq 'Live'

    $root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
    . (Join-Path $root '.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/common.ps1')
    $stage = Join-Path $root '.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2'
    $runId = [Guid]::NewGuid().ToString('N')
    $kind = 'groq-video-multiframe-live-v2'
    $modeName = $Mode.ToLowerInvariant()
    $scenarioName = if ($isLive) { 'live' } else { $Scenario }
    $run = Join-Path $stage "$modeName-$runId"
    $workerTemp = Join-Path $run 'worker-tmp'
    $liveLatch = Join-Path $stage 'multiframe-v2-live-once.json'
    $role = 'ht_video_acceptance'
    $database = "${role}_$runId"
    $name = "ht-video-v2-$runId"
    $labelKey = 'org.hustlytasker.video-multiframe-v2'
    $label = "$labelKey=$runId"
    $image = 'sha256:95206741a5b214807675e14165369d05b93a9cf692223b616d07cca227e74b0b'
    $decoder = 'sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21'
    $clip = Join-Path $videoStage 'decoder/synthetic-video.mp4'
    $launcher = Join-Path $PSScriptRoot 'run-ai-video-multiframe-live-v2.ps1'
    $runner = Join-Path $PSScriptRoot 'ai_video_multiframe_live.py'
    $guard = Join-Path $PSScriptRoot 'ai_video_multiframe_live_guard.py'
    $bootstrap = Join-Path $root '.local_backups/HT-AI-MVP-VIDEO-RETEST/bootstrap.py'
    $dotEnv = Join-Path $root '.env'
    $ownerSid = [Security.Principal.WindowsIdentity]::GetCurrent().User
    $systemSid = [Security.Principal.SecurityIdentifier]::new('S-1-5-18')

    function Assert-Private([string]$Path) {
        $item = Get-Item -LiteralPath $Path
        $acl = Get-Acl -LiteralPath $Path
        $rules = @($acl.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier]))
        $allowed = @($ownerSid.Value,$systemSid.Value)
        if (($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -or
            $acl.GetOwner([Security.Principal.SecurityIdentifier]) -ne $ownerSid -or
            ($item.PSIsContainer -and -not $acl.AreAccessRulesProtected) -or
            @($rules | Where-Object { $_.IdentityReference.Value -notin $allowed -or $_.AccessControlType -ne 'Allow' }).Count -or
            -not @($rules | Where-Object { $_.IdentityReference.Value -eq $ownerSid.Value }).Count) {
            throw 'V2 evidence requires private unlinked storage'
        }
    }

    function New-PrivateDirectory([string]$Path) {
        $acl = [Security.AccessControl.DirectorySecurity]::new()
        $acl.SetOwner($ownerSid)
        $acl.SetAccessRuleProtection($true,$false)
        foreach ($sid in $ownerSid,$systemSid) {
            $acl.AddAccessRule([Security.AccessControl.FileSystemAccessRule]::new($sid,'FullControl','ContainerInherit, ObjectInherit','None','Allow'))
        }
        [IO.DirectoryInfo]::new($Path).Create($acl)
        Assert-Private $Path
    }

    function Read-PrivateJson([string]$Path) {
        Assert-Private $Path
        if ((Get-Item -LiteralPath $Path).Length -gt 1048576) { throw 'V2 evidence file too large' }
        Get-Content -LiteralPath $Path -Raw -Encoding UTF8 | ConvertFrom-Json
    }

    function Docker-Step([string]$Step, [string[]]$DockerArguments) {
        $result = & docker --host 'npipe:////./pipe/docker_engine' @DockerArguments 2>$null
        if ($LASTEXITCODE -ne 0) { throw "Docker step failed: $Step" }
        $result
    }

    function Confirm-Network([string]$Id) {
        $net = @(Docker-Step 'inspect network' @('network','inspect',$Id) | ConvertFrom-Json)[0]
        if ($net.Id -ne $Id -or $net.Name -ne "$name-net" -or $net.Labels.$labelKey -ne $runId -or
            $net.Driver -ne 'bridge' -or $net.Scope -ne 'local' -or $net.Internal -or
            $net.Options.'com.docker.network.bridge.host_binding_ipv4' -ne '127.0.0.1') { throw 'Unexpected v2 network' }
        $net
    }

    function Confirm-Postgres([string]$Id) {
        $fields = (Docker-Step 'inspect PostgreSQL' @('inspect','--type','container','--format',
            '{{.Id}}|{{.Name}}|{{.Image}}|{{json .Config.Labels}}|{{json .Mounts}}|{{json .HostConfig.Tmpfs}}',$Id)) -split '\|',6
        $labels = $fields[3] | ConvertFrom-Json
        $mounts = $fields[4] | ConvertFrom-Json
        $tmpfs = $fields[5] | ConvertFrom-Json
        if ($Id -eq $htDevID -or $fields[0] -ne $Id -or $fields[1] -ne "/$name-pg" -or $fields[2] -ne $image -or
            $labels.$labelKey -ne $runId -or @($mounts | Where-Object Type -ne 'tmpfs').Count -or
            -not $tmpfs.'/var/lib/postgresql/data') { throw 'Unexpected v2 PostgreSQL ownership' }
    }

    function Run-Worker([string]$File,[string[]]$Arguments,[hashtable]$Values,[int]$Limit) {
        $info = New-HustlyDevelopmentProcessInfo -Repository $root -Values $Values -Mode check
        $info.Arguments = '-s -B "' + $File + '" ' + (($Arguments | ForEach-Object { '"' + $_ + '"' }) -join ' ')
        # The bootstrap needs the repo backend on sys.path. The runner pins it itself.
        if ($File -eq $bootstrap) {
            $info.EnvironmentVariables['PYTHONPATH'] = Join-Path $root 'backend'
        } else {
            # -E ignores inherited Python settings while retaining imports from scripts.
            $info.Arguments = '-E ' + $info.Arguments
        }
        foreach ($key in @($info.EnvironmentVariables.Keys)) {
            if ($key -match '^(HTTP_PROXY|HTTPS_PROXY|ALL_PROXY|NO_PROXY|AUTHORIZATION|[A-Z0-9_]*_API_KEY)$') {
                if (-not ($isLive -and $key -eq 'GROQ_API_KEY')) { $info.EnvironmentVariables.Remove($key) }
            }
        }
        $info.EnvironmentVariables['DJANGO_SETTINGS_MODULE'] = 'config.settings'
        $info.EnvironmentVariables['PGCONNECT_TIMEOUT'] = '10'
        $info.EnvironmentVariables['TEMP'] = $workerTemp
        $info.EnvironmentVariables['TMP'] = $workerTemp
        $info.CreateNoWindow = $true; $info.RedirectStandardOutput = $true; $info.RedirectStandardError = $true
        $process = [Diagnostics.Process]::new()
        $process.StartInfo = $info
        try {
            if (-not $process.Start()) { throw 'Could not start isolated v2 worker' }
            $out = $process.StandardOutput.ReadToEndAsync()
            $err = $process.StandardError.ReadToEndAsync()
            if (-not $process.WaitForExit($Limit * 1000)) {
                $process.Kill()
                $process.WaitForExit()
                throw 'Isolated v2 worker timed out'
            }
            $status = @($out.Result -split '\r?\n' | Where-Object { $_ -cmatch '^\{"status": "[A-Z_]+"(?:, "error": "[A-Za-z_0-9]+")?\}$' })
            $diagnostics = @($err.Result -split '\r?\n' | Where-Object { $_ -cmatch '^BOOTSTRAP_FAILED=[A-Za-z_]+$' })
            [ordered]@{exit=$process.ExitCode; status=$status; diagnostics=$diagnostics}
        } finally { $info.EnvironmentVariables.Remove('GROQ_API_KEY'); $process.Dispose() }
    }

    function Get-ArtifactHashes {
        $sources = @(Get-ChildItem -LiteralPath (Join-Path $root 'backend/apps/ai'),(Join-Path $root 'backend/config') -Recurse -File -Filter '*.py' |
            Where-Object Name -notlike 'test*' | Sort-Object FullName | ForEach-Object FullName)
        $sources += $bootstrap, (Join-Path $videoStage 'common.ps1'), (Join-Path $videoStage 'inventory.sql'),
            (Join-Path $PSScriptRoot 'start-backend-dev.ps1'), (Join-Path $PSScriptRoot 'ai-video-multiframe-criteria.md'),
            (Join-Path $PSScriptRoot 'ai_video_acceptance_guard.py'), (Join-Path $PSScriptRoot 'ai_video_acceptance_runner.py'),
            (Join-Path $PSScriptRoot 'ai_video_multiframe_rehearsal.py')
        $material = ($sources | ForEach-Object { Get-V2Sha256 $_ }) -join ':'
        $sha = [Security.Cryptography.SHA256]::Create()
        try { $inputHash = [BitConverter]::ToString($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($material))).Replace('-','').ToLowerInvariant() }
        finally { $sha.Dispose() }
        [ordered]@{
            fixture_sha256=Get-V2Sha256 $clip
            guard_sha256=Get-V2Sha256 $guard
            runner_sha256=Get-V2Sha256 $runner
            launcher_sha256=Get-V2Sha256 $launcher
            input_sha256=$inputHash
        }
    }

    function Snapshot-Development([string]$phase) {
        $tag = "video-v2-$runId-$phase"
        $null = Save-VideoInventory $htDevID $htDevDb $htDevSystem $tag
        $item = Get-Content -LiteralPath (Join-Path $videoStage "$tag.json") -Raw | ConvertFrom-Json
        if ($item.migrations.Count -ne 48 -or $item.tables.Count -ne 35 -or $item.video_migration_record_count -ne 1) {
            throw 'Development checkpoint differs from the reviewed v2 baseline'
        }
        $keys = 'database','system_id','tables','data','migrations','columns','constraints','indexes','sequences'
        $fingerprint = [ordered]@{}
        foreach ($key in $keys) { $fingerprint[$key] = $item.$key }
        $path = Join-Path $run "development-$phase.json"
        Save-V2NewJson $path $fingerprint
        Get-V2Sha256 $path
    }

    function Assert-NoParallelWorker {
        $workers = @(Get-CimInstance Win32_Process -Property Name,CommandLine | Where-Object {
            $_.Name -match '^(python.*|py|uvicorn|gunicorn|daphne|celery)\.exe$' -and
            $_.CommandLine -match '(?i)(manage\.py\s+runserver|controlled_live\.py|ai_video_acceptance_runner\.py|ai_video_multiframe_live\.py|ai_video_multiframe_rehearsal\.py|\bcelery\b|\buvicorn\b)'
        })
        if ($workers.Count) { throw 'Concurrent backend or provider worker detected' }
    }

    function Read-LiveGroqKey {
        $reader = [IO.File]::OpenText($dotEnv)
        $key = $null
        try {
            while ($null -ne ($line = $reader.ReadLine())) {
                if ($line -cmatch '^GROQ_API_KEY\s*=') {
                    if ($key -or $line -cnotmatch '^GROQ_API_KEY=[!-~]{16,512}$') { throw 'Groq key configuration invalid' }
                    $key = $line.Substring('GROQ_API_KEY='.Length)
                }
            }
        } finally { $line = $null; $reader.Dispose() }
        if (-not $key) { throw 'Groq key configuration missing' }
        $key
    }

    & git -C $root check-ignore --quiet -- $run
    if ($LASTEXITCODE -ne 0 -or ((Get-Item -LiteralPath (Split-Path -Parent $stage)).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw 'V2 evidence must be inside the unlinked ignored directory'
    }
    if (-not (Test-Path -LiteralPath $stage)) { New-PrivateDirectory $stage }
    Assert-Private $stage
    if ($isLive -and ([IO.Path]::GetFullPath($OwnerApproval) -ne (Join-Path $stage 'owner-live-v2-approval.json') -or
            (Test-Path -LiteralPath $liveLatch))) { throw 'Expected a new v2 live approval and unused latch' }
    New-PrivateDirectory $run
    New-Item -ItemType Directory -Path $workerTemp | Out-Null
    $receipt = [ordered]@{window_kind=$kind; mode=$modeName; scenario=$scenarioName; run_id=$runId; status='STOPPED'; cleanup='PENDING'}
    $networkId = $postgresId = $before = $previousLiveLatch = $null
    $values = @{}
    try {
        Assert-VideoSource
        Assert-NoParallelWorker
        $hashes = Get-ArtifactHashes
        $receipt.artifacts = $hashes
        if ($hashes.fixture_sha256 -cne '337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633') { throw 'V2 fixture hash mismatch' }
        & git -C $root check-ignore --quiet -- .env
        if ($LASTEXITCODE -ne 0 -or @(git -C $root ls-files -- .env).Count -or
            ((Get-Item -LiteralPath $dotEnv).Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw 'Development configuration is not private' }
        $envHash = Get-V2Sha256 $dotEnv
        if (Test-Path -LiteralPath $liveLatch) { $previousLiveLatch = Get-V2Sha256 $liveLatch }
        $before = Snapshot-Development 'before'
        $receipt.development_before_sha256 = $before
        $runningDecoders = @(Docker-Step 'inventory decoder jobs' @('ps','-aq','--filter','label=org.hustlytasker.video-job'))
        if ($isLive) {
            Assert-V2OwnerApproval (Read-PrivateJson $OwnerApproval) $hashes
        }
        if ($isLive -or $VerifyLiveReceipts) {
            $verifiedCases = @{}
            foreach ($prior in Get-ChildItem -LiteralPath $stage -Directory -Filter 'fake-*') {
                $previousWrapper = Join-Path $prior.FullName 'wrapper.json'
                if (-not (Test-Path -LiteralPath $previousWrapper -PathType Leaf)) { continue }
                Assert-Private $prior.FullName
                $preflightReceipt = Read-PrivateJson $previousWrapper
                if ($preflightReceipt.window_kind -ceq $kind -and $preflightReceipt.mode -ceq 'fake' -and
                    $preflightReceipt.status -ceq 'PASS' -and $preflightReceipt.cleanup -ceq 'PASS' -and $preflightReceipt.worker.exit -eq 0 -and
                    $preflightReceipt.development_unchanged -eq $true -and $preflightReceipt.live_latch_unchanged -eq $true -and
                    (($hashes.Keys | Where-Object { $preflightReceipt.artifacts.$_ -cne $hashes[$_] } | Measure-Object).Count -eq 0)) {
                    $verifiedCases[$preflightReceipt.scenario] = $true
                }
            }
            $requiredCases = 'success','partial-f1','partial-f2','partial-f3','partial-two','all-empty','malformed','timeout','rate-limit','auth','invalid-usage'
            if (@($requiredCases | Where-Object { -not $verifiedCases.ContainsKey($_) }).Count) { throw 'Matching keyless v2 rehearsals are required' }
            $receipt.live_receipts_verified = $true
        }
        # Docker Desktop does not publish ports from an internal bridge. The
        # host worker needs loopback PostgreSQL, while its fake egress is denied
        # separately by the Python runner and the guarded transport.
        $networkId = Docker-Step 'create loopback bridge' @('network','create','--driver','bridge','--label',$label,
            '--opt','com.docker.network.bridge.host_binding_ipv4=127.0.0.1',"$name-net")
        $null = Confirm-Network $networkId
        $password = [Convert]::ToBase64String([Guid]::NewGuid().ToByteArray() + [Guid]::NewGuid().ToByteArray())
        $priorPassword = [Environment]::GetEnvironmentVariable('POSTGRES_PASSWORD','Process')
        try {
            [Environment]::SetEnvironmentVariable('POSTGRES_PASSWORD',$password,'Process')
            $postgresId = Docker-Step 'create PostgreSQL' @('create','--pull','never','--name',"$name-pg",'--network',"$name-net",
                '--label',$label,'--publish','127.0.0.1::5432','--tmpfs','/var/lib/postgresql/data:rw,noexec,nosuid,size=512m',
                '-e',"POSTGRES_DB=$database",'-e',"POSTGRES_USER=$role",'-e','POSTGRES_PASSWORD',
                '-e','POSTGRES_HOST_AUTH_METHOD=scram-sha-256','-e','POSTGRES_INITDB_ARGS=--auth-host=scram-sha-256 --auth-local=trust',$image)
        } finally { [Environment]::SetEnvironmentVariable('POSTGRES_PASSWORD',$priorPassword,'Process'); $priorPassword = $null }
        Confirm-Postgres $postgresId
        $null = Docker-Step 'start PostgreSQL' @('start',$postgresId)
        $ready = $false
        for ($i=0; $i -lt 40; $i++) {
            & docker --host 'npipe:////./pipe/docker_engine' exec $postgresId pg_isready -q -h 127.0.0.1 -U $role -d $database *> $null
            if ($LASTEXITCODE -eq 0) { $ready=$true; break }
            Start-Sleep -Milliseconds 500
        }
        if (-not $ready) { throw 'Disposable v2 PostgreSQL not ready' }
        $peers = (Confirm-Network $networkId).Containers
        if (@($peers.PSObject.Properties).Count -ne 1 -or -not $peers.PSObject.Properties[$postgresId]) { throw 'Unexpected bridge peers' }
        $published = @(Docker-Step 'loopback bind' @('port',$postgresId,'5432/tcp'))
        if ($published.Count -ne 1 -or $published[0] -cnotmatch '^127\.0\.0\.1:([0-9]{4,5})$') { throw 'Unexpected disposable database binding' }
        $loopbackPort = [int]$Matches[1]
        if ($loopbackPort -lt 1024 -or $loopbackPort -gt 65535 -or $loopbackPort -eq 5432) { throw 'Invalid disposable database port' }
        $sql = "SELECT current_database() || '|' || system_identifier::text || '|' || current_setting('server_version_num') FROM pg_control_system()"
        $identity = (Docker-Step 'database identity' @('exec',$postgresId,'psql','-X','-qAt','-v','ON_ERROR_STOP=1','-U',$role,'-d',$database,'-c',$sql)) -split '\|'
        $system = $identity[1]
        if ($identity[0] -ne $database -or $identity[2] -ne '160014' -or $system -cnotmatch '^[0-9]{19}$' -or
            $system -eq $htDevSystem) { throw 'Disposable database identity mismatch' }
        $receipt.isolation = [ordered]@{container=$postgresId;network=$networkId;binding='127.0.0.1';database=$database;system_id=$system;port=$loopbackPort;tmpfs=$true}
        $values = @{
            DJANGO_ENVIRONMENT='development'; DJANGO_DEBUG='false'; DJANGO_ALLOWED_HOSTS='testserver,localhost,127.0.0.1'
            DJANGO_SECRET_KEY=([Guid]::NewGuid().ToString('N') + [Guid]::NewGuid().ToString('N'))
            DJANGO_MAILER_BACKEND='django.core.mail.backends.locmem.EmailBackend'; DJANGO_TRASH_PURGE_ENABLED='false'
            POSTGRES_DB=$database; POSTGRES_USER=$role; POSTGRES_PASSWORD=$password; POSTGRES_HOST='127.0.0.1'; POSTGRES_PORT=[string]$loopbackPort
            DJANGO_AI_LIVE_ENABLED='false'; DJANGO_AI_VIDEO_ENABLED='false'; DJANGO_AI_VIDEO_DECODER_IMAGE=$decoder; DJANGO_AI_VIDEO_MAX_FRAMES='1'
            DJANGO_AI_PROVIDER='groq'; DJANGO_AI_MODEL='openai/gpt-oss-120b'; DJANGO_AI_VISION_MODEL='qwen/qwen3.8-27b'
            DJANGO_AI_CONTROLLED_LIVE='false'; DJANGO_AI_FIXTURE_ENABLED='false'; DJANGO_AI_GROQ_FREE_TIER_CONFIRMED='true'
            DJANGO_AI_GROQ_TOKENS_PER_MINUTE='6000'; DJANGO_AI_VISION_TOKENS_PER_MINUTE='6000'
        }
        $receipt.bootstrap = Run-Worker $bootstrap @($database,$system,[string]$loopbackPort) $values 100
        if ($receipt.bootstrap.exit -ne 0) { throw 'Isolated schema bootstrap failed' }
        if ((Get-ArtifactHashes | ConvertTo-Json -Compress) -cne ($hashes | ConvertTo-Json -Compress)) { throw 'Reviewed artifacts changed' }
        $latch = [ordered]@{window_kind=$kind;run_id=$runId;mode=$modeName;scenario=$scenarioName;system_id=$system}
        $runnerArgs = @('--mode',$modeName,'--fake-scenario',$Scenario,'--run-id',$runId,'--database',$database,'--system-id',$system,'--loopback-port',[string]$loopbackPort)
        if ($isLive) {
            Assert-NoParallelWorker
            if ((Snapshot-Development 'before-dispatch') -ne $before -or (Get-V2Sha256 $dotEnv) -cne $envHash) {
                throw 'Development changed before dispatch'
            }
            Assert-V2OwnerApproval (Read-PrivateJson $OwnerApproval) $hashes
            $values.GROQ_API_KEY = Read-LiveGroqKey
            $latch.input_sha256 = $hashes.input_sha256
            Save-V2NewJson $liveLatch $latch
            $workerApproval = Join-Path $run 'live-approval.json'
            $approval = [ordered]@{window_kind=$kind;run_id=$runId;system_id=$system;api_budget_usd='0';
                max_vision_requests=3;max_synthesis_requests=1;min_spacing_seconds=61;max_reserved_tokens=18944;runtime_tpm=6000;
                owner_approved=$true;free_tier_confirmed=$true;model_access_confirmed=$true;quota_confirmed=$true;rehearsal_verified=$true;
                no_concurrent_usage_confirmed=$true;model_vision='qwen/qwen3.8-27b';model_synthesis='openai/gpt-oss-120b'}
            foreach ($key in $hashes.Keys) { $approval[$key] = $hashes[$key] }
            Save-V2NewJson $workerApproval $approval
            $runnerArgs += @('--live-approval',$workerApproval)
        } else {
            Save-V2NewJson (Join-Path $run 'rehearsal-once.json') $latch
        }
        $values.DJANGO_AI_LIVE_ENABLED = 'true'
        $values.DJANGO_AI_VIDEO_ENABLED = 'true'
        $receipt.worker = Run-Worker $runner $runnerArgs $values 540
        $receipt.result_path = Join-Path $run 'result.json'
        if ($receipt.worker.exit -ne 0) { throw 'V2 Django acceptance worker stopped' }
        $result = Read-PrivateJson $receipt.result_path
        Assert-V2Receipt $result $runId $modeName $scenarioName
        $receipt.result_sha256 = Get-V2Sha256 $receipt.result_path
        $receipt.ledger_sha256 = Get-V2Sha256 (Join-Path $run 'dispatch-guard.sqlite3')
        $receipt.outcome = $result.status
        $receipt.fake_dispatches = $result.fake_dispatch_count
        $receipt.reserved_tokens = $result.guard.reserved_tokens
        $receipt.status = 'PASS'
    } catch {
        $receipt.failure = $_.Exception.Message
    } finally {
        $values.Clear()
        $password = $null
        try {
            if ($postgresId) { Confirm-Postgres $postgresId; $null = Docker-Step 'remove owned PostgreSQL' @('rm','--force',$postgresId) }
            if ($networkId) {
                if (@((Confirm-Network $networkId).Containers.PSObject.Properties).Count) { throw 'Refusing a nonempty bridge' }
                $null = Docker-Step 'remove owned bridge' @('network','rm',$networkId)
            }
            $receipt.owned_containers_remaining = @(Docker-Step 'inspect owned containers' @('ps','-aq','--filter',"label=$label")).Count
            $receipt.owned_networks_remaining = @(Docker-Step 'inspect owned networks' @('network','ls','-q','--filter',"label=$label")).Count
            $receipt.owned_volumes_remaining = @(Docker-Step 'inspect owned volumes' @('volume','ls','-q','--filter',"label=$label")).Count
            $receipt.new_decoder_jobs_remaining = @(Docker-Step 'verify decoder jobs' @('ps','-aq','--filter','label=org.hustlytasker.video-job') |
                Where-Object { $_ -notin $runningDecoders }).Count
            if ($receipt.owned_containers_remaining -or $receipt.owned_networks_remaining -or $receipt.owned_volumes_remaining -or
                $receipt.new_decoder_jobs_remaining -or @(Get-ChildItem -LiteralPath $workerTemp -Force).Count) { throw 'V2 cleanup incomplete' }
            Remove-Item -LiteralPath $workerTemp
            if ($before) {
                $receipt.development_after_sha256 = Snapshot-Development 'after'
                $receipt.development_unchanged = $receipt.development_after_sha256 -ceq $before -and (Get-V2Sha256 $dotEnv) -ceq $envHash
                if (-not $receipt.development_unchanged) { throw 'Development or private configuration changed' }
            }
            if (-not $isLive) {
                $finalLatch = if (Test-Path -LiteralPath $liveLatch) { Get-V2Sha256 $liveLatch }
                $receipt.live_latch_unchanged = $finalLatch -ceq $previousLiveLatch
                if (-not $receipt.live_latch_unchanged) { throw 'Rehearsal altered the live latch' }
            }
            Assert-NoParallelWorker
            $receipt.cleanup = 'PASS'
        } catch {
            $receipt.cleanup = 'STOPPED'
            $receipt.cleanup_failure = $_.Exception.Message
        }
        if ($receipt.cleanup -ne 'PASS') { $receipt.status = 'STOPPED' }
        Save-V2NewJson (Join-Path $run 'wrapper.json') $receipt
        $receipt | ConvertTo-Json -Depth 8 -Compress
    }
    if ($receipt.status -ne 'PASS') { exit 1 }
}

if ($MyInvocation.InvocationName -ne '.') { Invoke-V2Acceptance }
