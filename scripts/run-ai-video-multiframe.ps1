[CmdletBinding()]
param([ValidateSet('full','empty-first','empty-two','malformed-first','malformed-middle','malformed-last',
    'malformed-all','empty-all','timeout','rate-limited','invalid-usage')][string]$Scenario = 'full')

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
. (Join-Path $PSScriptRoot 'start-backend-dev.ps1')

$stage = Join-Path $root '.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME'
$runId = [Guid]::NewGuid().ToString('N')
$run = Join-Path $stage "fake-$runId"
$workerTemp = Join-Path $stage "tmp-$runId"
$name = "ht-video-multiframe-$runId"
$role = 'ht_video_acceptance'
$database = "${role}_$runId"
$labelKey = 'org.hustlytasker.video-multiframe'
$label = "$labelKey=$runId"
$image = 'sha256:95206741a5b214807675e14165369d05b93a9cf692223b616d07cca227e74b0b'
$decoder = 'sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21'

& git -C $root check-ignore --quiet -- $run
if ($LASTEXITCODE -ne 0) { throw 'Synthetic receipts must be Git-ignored' }
if (-not (Test-Path -LiteralPath $stage)) { New-Item -ItemType Directory -Path $stage | Out-Null }
if ((Get-Item -LiteralPath $stage).Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Synthetic receipts require a regular directory' }
New-Item -ItemType Directory -Path $run | Out-Null
New-Item -ItemType Directory -Path $workerTemp | Out-Null

function Docker-Step([string]$Step, [string[]]$DockerArguments) {
    $result = & docker @DockerArguments 2>$null
    if ($LASTEXITCODE -ne 0) { throw "Docker step failed: $Step" }
    $result
}

function Confirm-Network([string]$Network) {
    $data = @(Docker-Step 'inspect network' @('network','inspect',$Network) | ConvertFrom-Json)[0]
    if ($data.Id -ne $Network -or $data.Name -ne "$name-net" -or $data.Labels.$labelKey -ne $runId -or
        $data.Driver -ne 'bridge' -or $data.Scope -ne 'local') { throw 'Unexpected rehearsal network' }
    $data
}

function Confirm-Container([string]$Container) {
    $facts = Docker-Step 'inspect database' @('inspect','--type','container','--format',
        '{{.Id}}|{{.Name}}|{{.Image}}|{{json .Config.Labels}}|{{json .Mounts}}|{{json .HostConfig.Tmpfs}}',$Container)
    $fields = $facts -split '\|',6
    $mounts = $fields[4] | ConvertFrom-Json
    $labels = $fields[3] | ConvertFrom-Json
    $tmpfs = $fields[5] | ConvertFrom-Json
    if ($fields[0] -ne $Container -or $fields[1] -ne "/$name-pg" -or $fields[2] -ne $image -or
        $labels.$labelKey -ne $runId -or @($mounts | Where-Object Type -ne 'tmpfs').Count -or
        -not $tmpfs.'/var/lib/postgresql/data') { throw 'Unexpected rehearsal database ownership or mounts' }
}

function Invoke-IsolatedPython([string]$File, [string[]]$Arguments, [hashtable]$Values, [int]$TimeoutSeconds) {
    $info = New-HustlyDevelopmentProcessInfo -Repository $root -Values $Values -Mode check
    $info.Arguments = '-B "' + $File + '" ' + (($Arguments | ForEach-Object { '"' + $_ + '"' }) -join ' ')
    $info.EnvironmentVariables['DJANGO_SETTINGS_MODULE'] = 'config.settings'
    $info.EnvironmentVariables['PYTHONPATH'] = Join-Path $root 'backend'
    $info.EnvironmentVariables['PGCONNECT_TIMEOUT'] = '10'
    $info.EnvironmentVariables['TEMP'] = $workerTemp
    $info.EnvironmentVariables['TMP'] = $workerTemp
    $info.CreateNoWindow = $true
    $info.RedirectStandardOutput = $true
    $info.RedirectStandardError = $true
    $process = [Diagnostics.Process]::new()
    $process.StartInfo = $info
    try {
        if (-not $process.Start()) { throw 'Could not start isolated Python process' }
        $stdout = $process.StandardOutput.ReadToEndAsync()
        $stderr = $process.StandardError.ReadToEndAsync()
        if (-not $process.WaitForExit($TimeoutSeconds * 1000)) {
            $process.Kill()
            $process.WaitForExit()
            throw 'Isolated Python process timed out'
        }
        [ordered]@{exit=$process.ExitCode; summary=@($stdout.Result -split "\r?\n" | Where-Object { $_ -match '^\{' });
            diagnostics=@($stderr.Result -split "\r?\n" | Where-Object { $_ -cmatch '^BOOTSTRAP_FAILED=[A-Za-z_]+$' })}
    } finally { $process.Dispose() }
}

$receipt = [ordered]@{run_id=$runId; window_kind='groq-video-quality-multiframe-fake-v2'; status='STOPPED';
    provider_requests=0; stage='isolated-database'; database=$database; scenario=$Scenario}
$networkId = $null
$containerId = $null
$values = @{}
$password = [Convert]::ToBase64String([Guid]::NewGuid().ToByteArray() + [Guid]::NewGuid().ToByteArray())
try {
    $networkId = Docker-Step 'create network' @('network','create','--driver','bridge','--label',$label,"$name-net")
    $null = Confirm-Network $networkId
    $prior = [Environment]::GetEnvironmentVariable('POSTGRES_PASSWORD','Process')
    try {
        [Environment]::SetEnvironmentVariable('POSTGRES_PASSWORD',$password,'Process')
        $containerId = Docker-Step 'create database' @('create','--pull','never','--name',"$name-pg",'--network',"$name-net",
            '--label',$label,'--publish','127.0.0.1::5432','--tmpfs','/var/lib/postgresql/data:rw,noexec,nosuid,size=512m',
            '-e',"POSTGRES_DB=$database",'-e',"POSTGRES_USER=$role",'-e','POSTGRES_PASSWORD',
            '-e','POSTGRES_HOST_AUTH_METHOD=scram-sha-256','-e','POSTGRES_INITDB_ARGS=--auth-host=scram-sha-256 --auth-local=trust',$image)
    } finally { [Environment]::SetEnvironmentVariable('POSTGRES_PASSWORD',$prior,'Process'); $prior = $null }
    Confirm-Container $containerId
    $null = Docker-Step 'start database' @('start',$containerId)
    $ready = $false
    for ($i=0; $i -lt 40; $i++) {
        & docker exec $containerId pg_isready -q -h 127.0.0.1 -U $role -d $database *> $null
        if ($LASTEXITCODE -eq 0) { $ready=$true; break }
        Start-Sleep -Milliseconds 500
    }
    if (-not $ready) { throw 'Rehearsal PostgreSQL did not become ready' }
    $peers = (Confirm-Network $networkId).Containers
    if (@($peers.PSObject.Properties).Count -ne 1 -or -not $peers.PSObject.Properties[$containerId]) { throw 'Unexpected network peers' }
    $portLine = @(Docker-Step 'loopback port' @('port',$containerId,'5432/tcp'))
    if ($portLine.Count -ne 1 -or $portLine[0] -cnotmatch '^127\.0\.0\.1:([0-9]{4,5})$') { throw 'Invalid database binding' }
    $port = [int]$Matches[1]
    if ($port -lt 1024 -or $port -gt 65535 -or $port -eq 5432) { throw 'Invalid disposable database port' }
    $sql = "SELECT current_database() || '|' || system_identifier::text || '|' || current_setting('server_version_num') FROM pg_control_system()"
    $identity = (Docker-Step 'database identity' @('exec',$containerId,'psql','-X','-qAt','-v','ON_ERROR_STOP=1','-U',$role,'-d',$database,'-c',$sql)) -split '\|'
    $system = $identity[1]
    if ($identity[0] -ne $database -or $identity[2] -ne '160014' -or $system -cnotmatch '^[0-9]{19}$' -or
        $system -eq '7671936116369391654') { throw 'Rehearsal database identity rejected' }
    $receipt.isolation = @{container=$containerId; network=$networkId; system_id=$system; port=$port; tmpfs=$true}
    $values = @{
        DJANGO_ENVIRONMENT='development'; DJANGO_DEBUG='false'; DJANGO_ALLOWED_HOSTS='testserver,localhost,127.0.0.1'
        DJANGO_SECRET_KEY=([Guid]::NewGuid().ToString('N') + [Guid]::NewGuid().ToString('N'))
        DJANGO_MAILER_BACKEND='django.core.mail.backends.locmem.EmailBackend'; DJANGO_TRASH_PURGE_ENABLED='false'
        POSTGRES_DB=$database; POSTGRES_USER=$role; POSTGRES_PASSWORD=$password; POSTGRES_HOST='127.0.0.1'; POSTGRES_PORT=[string]$port
        DJANGO_AI_LIVE_ENABLED='false'; DJANGO_AI_VIDEO_ENABLED='false'; DJANGO_AI_VIDEO_DECODER_IMAGE=$decoder; DJANGO_AI_VIDEO_MAX_FRAMES='1'
        DJANGO_AI_PROVIDER='groq'; DJANGO_AI_MODEL='openai/gpt-oss-120b'; DJANGO_AI_VISION_MODEL='qwen/qwen3.8-27b'
        DJANGO_AI_CONTROLLED_LIVE='false'; DJANGO_AI_FIXTURE_ENABLED='false'; DJANGO_AI_GROQ_FREE_TIER_CONFIRMED='true'
    }
    $runner = Join-Path $PSScriptRoot 'ai_video_multiframe_rehearsal.py'
    $runnerArguments = @('--run-id',$runId,'--database',$database,'--system-id',$system,'--loopback-port',[string]$port,'--scenario',$Scenario)
    $receipt.python_sha256 = (Get-FileHash -LiteralPath $runner -Algorithm SHA256).Hash
    $receipt.bootstrap = Invoke-IsolatedPython $runner ($runnerArguments + '--bootstrap') $values 100
    if ($receipt.bootstrap.exit -ne 0) { throw 'Isolated schema setup failed' }
    # Django uses its live code path, but this keyless worker installs only the fake transport.
    $values.DJANGO_AI_LIVE_ENABLED = 'true'
    $values.DJANGO_AI_VIDEO_ENABLED = 'true'
    $receipt.stage = 'fake-rehearsal'
    $receipt.result_path = Join-Path $run 'result.json'
    $receipt.rehearsal = Invoke-IsolatedPython $runner $runnerArguments $values 350
    if ($receipt.rehearsal.exit -ne 0) { throw 'Multiframe rehearsal did not pass' }
    $verified = Get-Content -LiteralPath $receipt.result_path -Raw -Encoding utf8 | ConvertFrom-Json
    $terminal = $Scenario -in @('timeout','rate-limited','invalid-usage')
    $noSynthesis = $Scenario -in @('empty-all','malformed-all')
    $slots = if ($terminal) {'F1'} elseif ($noSynthesis) {'F1,F2,F3'} else {'F1,F2,F3,text'}
    $reserve = if ($terminal) {4608} elseif ($noSynthesis) {13824} else {18944}
    if ($verified.status -ne 'PASS' -or $verified.window_kind -ne $receipt.window_kind -or
        $verified.provider_requests -ne 0 -or $verified.scenario -ne $Scenario -or
        ($verified.attempts.slot -join ',') -ne $slots -or $verified.reserved_tokens -ne $reserve -or
        $verified.normal_upload_capacity -ne 1 -or $verified.rehearsal_samples -ne 3 -or $verified.runtime_tpm -ne 6000) {
        throw 'Unexpected rehearsal result'
    }
    $receipt.status = 'PASS'
    $receipt.stage = 'completed'
} catch {
    $receipt.failure = $_.Exception.Message
} finally {
    $values.Clear()
    $password = $null
    try {
        if ($containerId) {
            Confirm-Container $containerId
            $null = Docker-Step 'remove owned database' @('rm','--force',$containerId)
        }
        if ($networkId) {
            $net = Confirm-Network $networkId
            if (@($net.Containers.PSObject.Properties).Count) { throw 'Refusing a nonempty network' }
            $null = Docker-Step 'remove owned network' @('network','rm',$networkId)
        }
        $receipt.owned_containers_remaining = @(Docker-Step 'recheck containers' @('ps','-aq','--filter',"label=$label")).Count
        $receipt.owned_networks_remaining = @(Docker-Step 'recheck networks' @('network','ls','-q','--filter',"label=$label")).Count
        $receipt.new_decoder_temp_dirs_remaining = @(Get-ChildItem -LiteralPath $workerTemp -Force).Count
        if ($receipt.owned_containers_remaining -or $receipt.owned_networks_remaining -or $receipt.new_decoder_temp_dirs_remaining) {
            throw 'Rehearsal cleanup incomplete'
        }
        Remove-Item -LiteralPath $workerTemp
        $receipt.cleanup = 'PASS'
    } catch {
        $receipt.cleanup = 'STOPPED'
        $receipt.status = 'STOPPED'
        $receipt.cleanup_failure = $_.Exception.Message
    }
    $receipt | ConvertTo-Json -Depth 8 | Tee-Object -FilePath (Join-Path $run 'summary.json')
}
if ($receipt.status -ne 'PASS') { exit 1 }
