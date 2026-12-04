[CmdletBinding()]
param()

function Assert-Phase3BF1Exception([string]$RecordText, [System.Collections.IDictionary]$EvidenceHashes) {
    $record = $RecordText | ConvertFrom-Json
    if ($record.run_id -cne '8ce902fea95946be96de706105b1ee09' -or $record.slot -cne 'F1') {
        throw 'Historical exception has an unexpected run or slot'
    }
    if ($record.approval -cne 'OWNER_APPROVED_CASE_C') { throw 'Historical exception lacks Owner approval' }
    # Normalize checkout line endings before hashing the whole approved record.
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $bytes = [Text.Encoding]::UTF8.GetBytes($RecordText.Replace("`r`n", "`n"))
        $digest = [BitConverter]::ToString($sha.ComputeHash($bytes)).Replace('-','').ToLowerInvariant()
    } finally { $sha.Dispose() }
    if ($digest -cne 'a0566e6ad1de0d22cee9fc1b3258156233c14d2fa68a26362a8ecafaa3b35c46') {
        throw 'Historical exception checksum differs from the approved record'
    }
    foreach ($name in 'result','wrapper','sqlite','latch') {
        if ($EvidenceHashes[$name] -cne $record.evidence_sha256.$name) {
            throw "Historical evidence checksum mismatch: $name"
        }
    }
    $record
}

function Assert-Phase3BHistoricalRun([string]$RunId, $Result, $Wrapper, $Exception) {
    $attempts = @($Result.guard.attempts)
    if ($Result.run_id -cne $RunId -or $Result.guard.run_id -cne $RunId -or $Wrapper.run_id -cne $RunId -or
        $Wrapper.cleanup -cne 'PASS' -or $Wrapper.owned_containers_remaining -ne 0 -or
        $Wrapper.owned_networks_remaining -ne 0 -or
        $Result.guard.sealed_reason -cnotin 'finished','workflow_failed','provider_attempt_failed' -or
        $attempts.Count -lt 1 -or $attempts.Count -ne $Result.guard.attempt_count) {
        throw "Historical run has no verified closed window: $RunId"
    }
    if ($RunId -ceq $Exception.run_id) {
        if ($attempts.Count -ne 1 -or $attempts[0].slot -cne $Exception.slot -or
            $Wrapper.isolation.system_id -cne $Exception.database_system_id -or
            $Wrapper.database -cne $Exception.database -or $Wrapper.isolation.tmpfs -isnot [bool] -or
            -not $Wrapper.isolation.tmpfs -or $Wrapper.isolation.isolated -isnot [bool] -or
            -not $Wrapper.isolation.isolated) { throw 'Approved F1 cleanup or database identity is missing' }
        return
    }
    $settlements = @($Result.governance)
    if ($settlements.Count -ne $attempts.Count) { throw "Historical settlement is missing: $RunId" }
    for ($i=0; $i -lt $attempts.Count; $i++) {
        $expected = switch -CaseSensitive ($attempts[$i].state) {
            'validated' { 'SUCCEEDED' }
            'failed' { 'RECONCILED' }
            default { throw "Historical attempt outcome is unresolved: $RunId" }
        }
        if ($settlements[$i].status -cne $expected -or $settlements[$i].usage_status -cne 'REPORTED' -or
            $settlements[$i].model -cne $attempts[$i].model -or $settlements[$i].provider -cne 'groq') {
            throw "Historical settlement is unverified: $RunId"
        }
    }
}

function Assert-Phase3BAbortedRun([string]$RunId, $Wrapper, $Preservation, [string[]]$Entries, [System.Collections.IDictionary]$Hashes) {
    if ($RunId -cne '746256c63ad74e73a03c1c87c6d98573' -or $Wrapper.run_id -cne $RunId -or $Preservation.run_id -cne $RunId) {
        throw 'Unexpected v2 aborted run identity'
    }
    $expected = [ordered]@{
        wrapper = '122babfa0b3276887f37fd85dabab50092e66a4997401e6d883c8c7f33ef2bd1'
        preservation = '5534159ac6ba20ad2db1d24a93f4a2c7b91f8a943dc3f5232a249f42f2f7e9f2'
        approval = '81be6ab64c024792a6ad7cd4904e4feb52f374407365a53e3bb92216ff18d78e'
        before = '555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8'
        after = '555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8'
    }
    foreach ($key in $expected.Keys) {
        if ($Hashes[$key] -cne $expected[$key]) { throw "V2 aborted evidence checksum mismatch: $key" }
    }
    if (($Entries | Sort-Object) -join ',' -cne 'development-after.json,development-before.json,wrapper.json' -or
        $Wrapper.window_kind -cne 'groq-video-multiframe-live-v2' -or $Wrapper.mode -cne 'live' -or
        $Wrapper.status -cne 'STOPPED' -or $Wrapper.cleanup -cne 'PASS' -or
        $Wrapper.failure -cnotmatch 'PSCustomObject.*SwitchParameter' -or
        $Wrapper.artifacts.launcher_sha256 -cne '4a920dd14d7a1d543c5cc82f55c0920770ace365f27f0fd5547e10c1d7a9f673' -or
        $Wrapper.PSObject.Properties.Name -ccontains 'isolation' -or
        $Wrapper.PSObject.Properties.Name -ccontains 'bootstrap' -or
        $Wrapper.PSObject.Properties.Name -ccontains 'worker' -or
        $Preservation.status -cne 'BLOCKED_BEFORE_DISPATCH' -or $Preservation.launcher_exit -ne 1 -or
        $Preservation.provider_requests -ne 0 -or $Preservation.reserved_tokens -ne 0 -or
        $Preservation.v2_live_latch_present -cne $false -or $Preservation.postgres_test_created -cne $false -or
        $Preservation.live_workers -ne 0 -or $Preservation.development_unchanged -cne $true -or
        $Preservation.wrapper_sha256 -cne $Hashes.wrapper -or $Preservation.owner_approval_sha256 -cne $Hashes.approval -or
        $Hashes.before -cne $Wrapper.development_before_sha256 -or $Hashes.after -cne $Wrapper.development_after_sha256) {
        throw 'V2 aborted run does not prove a stop before dispatch'
    }
    'ABORTED_BEFORE_DISPATCH'
}

function Get-Phase3BLedgerSql {
    @'
BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY;
SELECT json_build_object(
    'read_only', current_setting('transaction_read_only'),
    'database', current_database(),
    'system_id', (SELECT system_identifier::text FROM pg_control_system()),
    'version', current_setting('server_version_num'),
    'migrations', (SELECT count(*) FROM public.django_migrations),
    'historical_database_present', EXISTS (
        SELECT 1 FROM pg_database WHERE datname = 'ht_video_acceptance_8ce902fea95946be96de706105b1ee09'),
    'held', (SELECT count(*) FROM public.ai_aidispatchreservation WHERE status = 'HELD'),
    'unresolved', (SELECT count(*) FROM public.ai_aidispatch WHERE status IN ('RESERVED','DISPATCHING','OUTCOME_UNKNOWN')),
    'active_buckets', (SELECT count(*) FROM public.ai_aibudgetbucket WHERE active_count > 0 OR reserved_amount > 0)
);
ROLLBACK;
'@
}

function Assert-Phase3BInactiveLedger($Ledger) {
    if ($Ledger.read_only -cne 'on') { throw 'Ledger must be checked in a read-only transaction' }
    foreach ($name in 'held','unresolved','active_buckets') {
        $count = $Ledger.$name
        if (($count -isnot [int] -and $count -isnot [long]) -or $count -ne 0) {
            throw "Active ledger check failed: $name"
        }
    }
    if ($Ledger.historical_database_present -isnot [bool] -or $Ledger.historical_database_present) {
        throw 'Historical database cleanup could not be verified'
    }
}

function Invoke-Phase3BKeylessPreflight {
    $ErrorActionPreference = 'Stop'
    $root = Split-Path -Parent $PSScriptRoot
    $archives = Join-Path $root '.local_backups'
    $stage = Join-Path $archives 'HT-AI-MVP-VIDEO-LIVE'
    $runId = '8ce902fea95946be96de706105b1ee09'
    $historical = Join-Path $stage "live-$runId"
    $v2Stage = Join-Path $archives 'HT-AI-MVP-VIDEO-MULTIFRAME-V2'

    function Docker-ReadOnly([string[]]$Arguments) {
        $output = & docker --host 'npipe:////./pipe/docker_engine' @Arguments
        if ($LASTEXITCODE -ne 0) { throw 'Docker evidence check failed' }
        $output
    }
    function Read-Hash([string]$Path) {
        $item = Get-Item -LiteralPath $Path
        if ($item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw 'Preflight evidence must be a regular file'
        }
        (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
    }

    $evidenceHashes = [ordered]@{
        result = Read-Hash (Join-Path $historical 'result.json')
        wrapper = Read-Hash (Join-Path $historical 'wrapper.json')
        sqlite = Read-Hash (Join-Path $historical 'dispatch.sqlite')
        latch = Read-Hash (Join-Path $stage 'video-live-once.json')
    }
    $recordPath = Join-Path $root 'documentation/AI_PHASE3B_HISTORICAL_F1_EXCEPTION.json'
    $record = Assert-Phase3BF1Exception (Get-Content -LiteralPath $recordPath -Raw -Encoding UTF8) $evidenceHashes
    $wrapper = Get-Content -LiteralPath (Join-Path $historical 'wrapper.json') -Raw | ConvertFrom-Json
    $resources = @(
        (Docker-ReadOnly @('ps','-aq','--filter',"id=$($wrapper.isolation.container)"))
        (Docker-ReadOnly @('network','ls','-q','--filter',"id=$($wrapper.isolation.network)"))
    )
    foreach ($label in "org.hustlytasker.video-acceptance=$runId",'org.hustlytasker.video-multiframe-v2') {
        $resources += @(Docker-ReadOnly @('ps','-aq','--filter',"label=$label"))
        $resources += @(Docker-ReadOnly @('network','ls','-q','--filter',"label=$label"))
        $resources += @(Docker-ReadOnly @('volume','ls','-q','--filter',"label=$label"))
    }
    $listeners = [Net.NetworkInformation.IPGlobalProperties]::GetIPGlobalProperties().GetActiveTcpListeners()
    if ($resources.Count -or @($listeners | Where-Object Port -eq $wrapper.isolation.port).Count -or
        (Test-Path -LiteralPath (Join-Path $v2Stage 'multiframe-v2-live-once.json'))) {
        throw 'Historical cleanup or unused v2 window could not be verified'
    }
    $workers = @(Get-CimInstance Win32_Process -Property Name,CommandLine | Where-Object {
        $_.Name -match '^(python.*|py|uvicorn|gunicorn|daphne|celery)\.exe$' -and
        $_.CommandLine -match '(?i)(manage\.py\s+runserver|controlled_live\.py|ai_video_acceptance_runner\.py|ai_video_multiframe_live\.py|ai_video_multiframe_rehearsal\.py|\bcelery\b|\buvicorn\b)'
    })
    if ($workers.Count) { throw 'Concurrent backend or provider worker detected' }

    $dev = '49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe'
    $pg = @('exec','-i',$dev,'psql','-X','-qAt','-v','ON_ERROR_STOP=1','-U','hustlytasker_user','-d','hustlytasker_db')
    $inventory = (Get-Phase3BLedgerSql) | & docker --host 'npipe:////./pipe/docker_engine' @pg
    if ($LASTEXITCODE -ne 0) { throw 'Read-only PostgreSQL inventory failed' }
    $ledger = $inventory | ConvertFrom-Json
    if ($ledger.database -cne 'hustlytasker_db' -or $ledger.system_id -cne '7671936116369391654' -or
        $ledger.version -cne '160014' -or $ledger.migrations -ne 48) {
        throw 'Development PostgreSQL identity or migration baseline changed'
    }
    Assert-Phase3BInactiveLedger $ledger

    $abortedId = '746256c63ad74e73a03c1c87c6d98573'
    $aborted = @(Get-ChildItem -LiteralPath $v2Stage -Force -Filter 'live-*')
    if ($aborted.Count -ne 1 -or $aborted[0].Name -cne "live-$abortedId" -or
        -not $aborted[0].PSIsContainer -or ($aborted[0].Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw 'Unexpected v2 live history'
    }
    $abortedPath = $aborted[0].FullName
    $abortedWrapper = Join-Path $abortedPath 'wrapper.json'
    $preservation = Join-Path $archives 'HT-AI-MVP-PHASE3B/execution-e775e951f25943d88a23224325ea122a/preservation.json'
    $oldApproval = Join-Path $v2Stage 'owner-live-v2-approval.json'
    $archivedApproval = Join-Path $v2Stage "owner-live-v2-approval.aborted-$abortedId.json"
    if (Test-Path -LiteralPath $archivedApproval) {
        if (Test-Path -LiteralPath $oldApproval) { throw 'Canonical live approval is already occupied' }
        $oldApproval = $archivedApproval
    }
    $abortedHashes = [ordered]@{
        wrapper = Read-Hash $abortedWrapper; preservation = Read-Hash $preservation; approval = Read-Hash $oldApproval
        before = Read-Hash (Join-Path $abortedPath 'development-before.json')
        after = Read-Hash (Join-Path $abortedPath 'development-after.json')
    }
    $abortedStatus = Assert-Phase3BAbortedRun $abortedId (Get-Content -LiteralPath $abortedWrapper -Raw | ConvertFrom-Json) `
        (Get-Content -LiteralPath $preservation -Raw | ConvertFrom-Json) `
        @(Get-ChildItem -LiteralPath $abortedPath -Force -Name) $abortedHashes

    $found = @{}
    foreach ($archive in Get-ChildItem -LiteralPath $archives -Directory -Filter 'HT-AI-MVP-VIDEO-*') {
        foreach ($run in Get-ChildItem -LiteralPath $archive.FullName -Directory -Filter 'live-*') {
            $id = $run.Name.Substring(5)
            if ($id -cnotmatch '^[0-9a-f]{32}$' -or $found.ContainsKey($id) -or
                ($id -ceq $runId -and $run.FullName -cne $historical)) {
                throw 'Unexpected or duplicate historical video run'
            }
            if ($id -ceq $abortedId) {
                if ($run.FullName -cne $abortedPath) { throw 'Unexpected location for the v2 aborted run' }
                $found[$id] = $abortedStatus
                continue
            }
            $result = Get-Content -LiteralPath (Join-Path $run.FullName 'result.json') -Raw | ConvertFrom-Json
            $summary = Get-Content -LiteralPath (Join-Path $run.FullName 'wrapper.json') -Raw | ConvertFrom-Json
            Assert-Phase3BHistoricalRun $id $result $summary $record
            $found[$id] = $true
        }
    }
    foreach ($id in $runId,$abortedId,'245cf0f2086242b2b887e8cc45f32a1a','2ee48f2b4e054709ba973c0d94e80629','7ae4325771774a63a9c7211945afedd5') {
        if (-not $found.ContainsKey($id)) { throw "Historical video run is missing: $id" }
    }

    $pins = [ordered]@{
        'scripts/ai_video_multiframe_live_guard.py' = '6cecfedf7632682491f35611a4cb45e0ceeada4021c66b912bfb6a8e5ce7124f'
        'scripts/ai_video_multiframe_live.py' = '606fe8492629df913dbddedeb4370b4e718b5574eeb7ec90f839b23221e46173'
        'scripts/run-ai-video-multiframe-live-v2.ps1' = '12b66f0915c0852abbc2649fb39dc15cc7a6648baf18e33c501f4cdb68f0ac95'
        '.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/decoder/synthetic-video.mp4' = '337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633'
    }
    foreach ($path in $pins.Keys) {
        if ((Read-Hash (Join-Path $root $path)) -cne $pins[$path]) { throw "Reviewed artifact changed: $path" }
    }
    $rehearsal = Join-Path $archives 'HT-AI-MVP-PHASE3B/launcher-fix-20261202-a1d978c7/rehearsal-verification.json'
    if ((Read-Hash $rehearsal) -cne '59c6c32269e6efc0bd384ec91ec7cf5d2f16587b089d71506a2b79d0aa0509d6') {
        throw 'V2 rehearsal checkpoint checksum mismatch'
    }
    $matrix = Get-Content -LiteralPath $rehearsal -Raw -Encoding UTF8 | ConvertFrom-Json
    $requiredCases = 'success','partial-f1','partial-f2','partial-f3','partial-two','all-empty','malformed','timeout','rate-limit','auth','invalid-usage','verify-live-receipts'
    foreach ($case in $requiredCases) {
        $match = @($matrix.cases | Where-Object case -CEQ $case)
        if ($match.Count -ne 1 -or $match[0].exit -ne 0 -or $match[0].cleanup -cne 'PASS') {
            throw "V2 prerequisite rehearsal missing: $case"
        }
        $receiptPath = Join-Path $v2Stage "fake-$($match[0].run_id)"
        foreach ($item in @(@('wrapper.json','wrapper_sha256'),@('result.json','result_sha256'),@('dispatch-guard.sqlite3','ledger_sha256'))) {
            if ((Read-Hash (Join-Path $receiptPath $item[0])) -cne $match[0].($item[1])) { throw "V2 rehearsal digest changed: $case" }
        }
    }
    $inputHash = 'e9aaf35984576bd6b06993e5a1f45cf3231dc70b65f31f83e52983d8ec7c1e93'
    $verified = $matrix.cases | Where-Object case -CEQ 'verify-live-receipts'
    $verifiedWrapper = Get-Content -LiteralPath (Join-Path $v2Stage "fake-$($verified.run_id)/wrapper.json") -Raw | ConvertFrom-Json
    if ($verified.run_id -cne '87eb3aead76e4d9f9575b50d461fab1c' -or -not $verifiedWrapper.live_receipts_verified -or
        $verifiedWrapper.artifacts.input_sha256 -cne $inputHash -or
        $verifiedWrapper.artifacts.launcher_sha256 -cne $pins['scripts/run-ai-video-multiframe-live-v2.ps1']) {
        throw 'V2 shared branch rehearsal does not match the new baseline'
    }
    $sources = @(Get-ChildItem -LiteralPath (Join-Path $root 'backend/apps/ai'),(Join-Path $root 'backend/config') -Recurse -File -Filter '*.py' |
        Where-Object Name -notlike 'test*' | Sort-Object FullName | ForEach-Object FullName)
    $sources += @('.local_backups/HT-AI-MVP-VIDEO-RETEST/bootstrap.py','.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/common.ps1',
        '.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/inventory.sql','scripts/start-backend-dev.ps1','scripts/ai-video-multiframe-criteria.md',
        'scripts/ai_video_acceptance_guard.py','scripts/ai_video_acceptance_runner.py','scripts/ai_video_multiframe_rehearsal.py' |
        ForEach-Object { Join-Path $root $_ })
    $material = ($sources | ForEach-Object { Read-Hash $_ }) -join ':'
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        $digest = [BitConverter]::ToString($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($material))).Replace('-','').ToLowerInvariant()
    } finally { $sha.Dispose() }
    if ($digest -cne $inputHash) { throw 'V2 reviewed runtime inputs changed' }
    $decoder = 'sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21'
    if ((Docker-ReadOnly @('image','inspect',$decoder,'--format','{{.Id}}')) -cne $decoder) {
        throw 'Pinned FFmpeg image unavailable'
    }
    [ordered]@{
        status = 'KEYLESS_PREFLIGHT_PASS'; run_id = $record.run_id; slot = $record.slot
        approval = $record.approval; settlement = $record.settlement; record_sha256 = Read-Hash $recordPath
        historical_video_runs = $found.Count; aborted_run = $abortedId; aborted_classification = $abortedStatus
        rehearsal_run = $verified.run_id; rehearsal_cases = $requiredCases.Count - 1
        hashes = [ordered]@{launcher_sha256=$verifiedWrapper.artifacts.launcher_sha256; input_sha256=$digest
            guard_sha256=$pins['scripts/ai_video_multiframe_live_guard.py']; runner_sha256=$pins['scripts/ai_video_multiframe_live.py']
            fixture_sha256=$pins['.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/decoder/synthetic-video.mp4']}
        active_ledger = $ledger; provider_requests = 0; live_latch_created = $false
    } | ConvertTo-Json -Depth 5
}

if ($MyInvocation.InvocationName -ne '.') { Invoke-Phase3BKeylessPreflight }
