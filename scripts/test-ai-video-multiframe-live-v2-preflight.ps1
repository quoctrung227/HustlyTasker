[CmdletBinding()]
param([switch]$WithPostgres)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'check-ai-video-multiframe-live-v2-preflight.ps1')
$root = Split-Path -Parent $PSScriptRoot
$recordText = Get-Content -LiteralPath (Join-Path $root 'documentation/AI_PHASE3B_HISTORICAL_F1_EXCEPTION.json') -Raw -Encoding UTF8
$record = $recordText | ConvertFrom-Json
$hashes = @{}
foreach ($part in $record.evidence_sha256.PSObject.Properties) { $hashes[$part.Name] = $part.Value }
$passed = 0

function Pass([string]$Description) {
    $script:passed++
    "PASS $Description"
}

function Expect-Rejected([string]$Description,[string]$Expected,[scriptblock]$Action) {
    try { & $Action | Out-Null } catch {
        if (-not $_.Exception.Message.Contains($Expected)) { throw }
        Pass $Description
        return
    }
    throw "Unexpected acceptance: $Description"
}

$approved = Assert-Phase3BF1Exception $recordText $hashes
if ($approved.settlement -cne 'UNVERIFIED') { throw 'Settlement was changed' }
Pass 'Owner-approved record retains UNVERIFIED settlement'

Expect-Rejected 'different run ID' 'unexpected run or slot' {
    Assert-Phase3BF1Exception ($recordText.Replace($record.run_id, 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb')) $hashes
}
Expect-Rejected 'different frame' 'unexpected run or slot' {
    Assert-Phase3BF1Exception ($recordText.Replace('"F1"', '"F2"')) $hashes
}
Expect-Rejected 'changed approved record digest' 'approved record' {
    Assert-Phase3BF1Exception ($recordText.Replace('4608', '4609')) $hashes
}
$tamperedEvidence = $hashes.Clone()
$tamperedEvidence.sqlite = '0' * 64
Expect-Rejected 'changed SQLite digest' 'checksum mismatch: sqlite' {
    Assert-Phase3BF1Exception $recordText $tamperedEvidence
}
Expect-Rejected 'missing Owner approval' 'lacks Owner approval' {
    $missing = $recordText | ConvertFrom-Json
    $missing.PSObject.Properties.Remove('approval')
    Assert-Phase3BF1Exception ($missing | ConvertTo-Json -Depth 5) $hashes
}

$result = [pscustomobject]@{
    run_id = $record.run_id; guard = @{
        run_id = $record.run_id; sealed_reason = 'provider_attempt_failed'; attempt_count = 1
        attempts = @(@{slot='F1'; model=$record.model; state='failed'})
    }
}
$summary = [pscustomobject]@{
    run_id=$record.run_id; database=$record.database
    cleanup='PASS'; owned_containers_remaining=0; owned_networks_remaining=0
    isolation=@{system_id=$record.database_system_id; tmpfs=$true; isolated=$true}
}
Assert-Phase3BHistoricalRun $record.run_id $result $summary $approved
Pass 'exact sealed F1 in the cleaned tmpfs cluster qualifies'
Expect-Rejected 'missing cleanup proof' 'cleanup or database identity' {
    $summary.isolation.tmpfs = $false
    Assert-Phase3BHistoricalRun $record.run_id $result $summary $approved
}
$summary.isolation.tmpfs = $true

$otherId = 'cccccccccccccccccccccccccccccccc'
$result.run_id = $result.guard.run_id = $summary.run_id = $otherId
Expect-Rejected 'unverified F1 from another run' 'Historical settlement' {
    Assert-Phase3BHistoricalRun $otherId $result $summary $approved
}
$result | Add-Member -NotePropertyName governance -NotePropertyValue @(@{
    status='RECONCILED'; usage_status='REPORTED'; provider='groq'; model=$record.model
})
Assert-Phase3BHistoricalRun $otherId $result $summary $approved
Pass 'another run still requires its own reported settlement'

$abortedId = '746256c63ad74e73a03c1c87c6d98573'
$abortedHashes = @{
    wrapper = '122babfa0b3276887f37fd85dabab50092e66a4997401e6d883c8c7f33ef2bd1'
    preservation = '5534159ac6ba20ad2db1d24a93f4a2c7b91f8a943dc3f5232a249f42f2f7e9f2'
    approval = '81be6ab64c024792a6ad7cd4904e4feb52f374407365a53e3bb92216ff18d78e'
    before = '555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8'
    after = '555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8'
}
$stoppedWrapper = [pscustomobject]@{
    run_id=$abortedId; window_kind='groq-video-multiframe-live-v2'; mode='live'; status='STOPPED'; cleanup='PASS'
    failure='Cannot convert PSCustomObject to SwitchParameter'
    artifacts=@{launcher_sha256='4a920dd14d7a1d543c5cc82f55c0920770ace365f27f0fd5547e10c1d7a9f673'}
    development_before_sha256=$abortedHashes.before; development_after_sha256=$abortedHashes.after
}
$stoppedCheck = [pscustomobject]@{
    run_id=$abortedId; status='BLOCKED_BEFORE_DISPATCH'; launcher_exit=1
    provider_requests=0; reserved_tokens=0; v2_live_latch_present=$false; postgres_test_created=$false; live_workers=0
    development_unchanged=$true; wrapper_sha256=$abortedHashes.wrapper; owner_approval_sha256=$abortedHashes.approval
}
$stoppedEntries = 'development-after.json','development-before.json','wrapper.json'
if ((Assert-Phase3BAbortedRun $abortedId $stoppedWrapper $stoppedCheck $stoppedEntries $abortedHashes) -cne 'ABORTED_BEFORE_DISPATCH') {
    throw 'Expected the specifically approved run to qualify'
}
Pass 'exact v2 zero-dispatch checkpoint qualifies'
Expect-Rejected 'a different v2 run cannot use the classification' 'Unexpected v2 aborted run identity' {
    Assert-Phase3BAbortedRun $otherId $stoppedWrapper $stoppedCheck $stoppedEntries $abortedHashes
}
foreach ($key in $abortedHashes.Keys) {
    $changed = $abortedHashes.Clone()
    $changed[$key] = '0' * 64
    Expect-Rejected "tampered v2 aborted $key" 'evidence checksum mismatch' {
        Assert-Phase3BAbortedRun $abortedId $stoppedWrapper $stoppedCheck $stoppedEntries $changed
    }
}
foreach ($entry in 'live-approval.json','result.json','dispatch-guard.sqlite3','provider-response-F1.json') {
    Expect-Rejected "unexpected aborted artifact $entry" 'does not prove a stop before dispatch' {
        Assert-Phase3BAbortedRun $abortedId $stoppedWrapper $stoppedCheck ($stoppedEntries + $entry) $abortedHashes
    }
}
foreach ($field in 'provider_requests','reserved_tokens','v2_live_latch_present','postgres_test_created','live_workers') {
    $previous = $stoppedCheck.$field
    $stoppedCheck.$field = 1
    Expect-Rejected "nonzero aborted checkpoint field $field" 'does not prove a stop before dispatch' {
        Assert-Phase3BAbortedRun $abortedId $stoppedWrapper $stoppedCheck $stoppedEntries $abortedHashes
    }
    $stoppedCheck.$field = $previous
}
foreach ($field in 'isolation','bootstrap','worker') {
    $stoppedWrapper | Add-Member -NotePropertyName $field -NotePropertyValue $null
    Expect-Rejected "aborted wrapper has $field evidence" 'does not prove a stop before dispatch' {
        Assert-Phase3BAbortedRun $abortedId $stoppedWrapper $stoppedCheck $stoppedEntries $abortedHashes
    }
    $stoppedWrapper.PSObject.Properties.Remove($field)
}

$ledger = [pscustomobject]@{read_only='on'; held=0; unresolved=0; active_buckets=0; historical_database_present=$false}
foreach ($field in 'held','unresolved','active_buckets') {
    $ledger.$field = 1
    Expect-Rejected "active ledger $field" "Active ledger check failed: $field" { Assert-Phase3BInactiveLedger $ledger }
    $ledger.$field = 0
}
$ledger.historical_database_present = $true
Expect-Rejected 'historical database still exists' 'cleanup could not be verified' { Assert-Phase3BInactiveLedger $ledger }

if ($WithPostgres) {
    $runId = [guid]::NewGuid().ToString('N')
    $name = "ht-phase3b-held-$runId"
    $label = "org.hustlytasker.phase3b-held-test=$runId"
    $image = 'sha256:95206741a5b214807675e14165369d05b93a9cf692223b616d07cca227e74b0b'
    $endpoint = 'npipe:////./pipe/docker_engine'
    $dockerRun = @('run','-d','--pull','never','--network','none','--label',$label,'--name',$name,
        '--tmpfs','/var/lib/postgresql/data:rw,noexec,nosuid,size=128m','-e','POSTGRES_HOST_AUTH_METHOD=trust',$image)
    $container = & docker --host $endpoint @dockerRun
    if ($LASTEXITCODE -ne 0 -or $container -cnotmatch '^[a-f0-9]{64}$') { throw 'Disposable PostgreSQL could not start' }
    try {
        $format = '{{.Id}}|{{.HostConfig.NetworkMode}}|{{json .Config.Labels}}|{{json .HostConfig.Tmpfs}}'
        $ownership = & docker --host $endpoint inspect --type container --format $format $container
        if ($LASTEXITCODE -ne 0) { throw 'Disposable PostgreSQL inspection failed' }
        $identity = $ownership -split '\|',4
        $labels = $identity[2] | ConvertFrom-Json
        $tmpfs = $identity[3] | ConvertFrom-Json
        if ($identity[0] -cne $container -or $identity[1] -cne 'none' -or
            $labels.'org.hustlytasker.phase3b-held-test' -cne $runId -or
            -not $tmpfs.'/var/lib/postgresql/data') { throw 'Disposable PostgreSQL ownership check failed' }
        $ready = $false
        for ($i=0; $i -lt 40; $i++) {
            & docker --host $endpoint exec $container pg_isready -q -U postgres -d postgres *> $null
            if ($LASTEXITCODE -eq 0) { $ready = $true; break }
            Start-Sleep -Milliseconds 500
        }
        if (-not $ready) { throw 'Disposable PostgreSQL is not ready' }

        $fixture = @'
CREATE TABLE public.django_migrations (id integer);
CREATE TABLE public.ai_aidispatch (status text);
CREATE TABLE public.ai_aidispatchreservation (status text);
CREATE TABLE public.ai_aibudgetbucket (active_count integer, reserved_amount numeric);
INSERT INTO public.ai_aidispatchreservation (status) VALUES ('HELD');
'@
        $pg = @('exec','-i',$container,'psql','-X','-qAt','-v','ON_ERROR_STOP=1','-U','postgres','-d','postgres')
        $fixture | & docker --host $endpoint @pg
        if ($LASTEXITCODE -ne 0) { throw 'Disposable reservation fixture failed' }
        $observed = (Get-Phase3BLedgerSql) | & docker --host $endpoint @pg
        if ($LASTEXITCODE -ne 0) { throw 'Disposable read-only ledger query failed' }
        $held = $observed | ConvertFrom-Json
        if ($held.database -cne 'postgres' -or $held.system_id -in '7671936116369391654','7713098444570587181' -or
            $held.held -ne 1) { throw 'Expected one HELD row on disposable PostgreSQL' }
        Expect-Rejected 'actual HELD row read from isolated PostgreSQL' 'Active ledger check failed: held' {
            Assert-Phase3BInactiveLedger $held
        }
    } finally {
        $owned = @(& docker --host $endpoint ps -aq --filter "id=$container" --filter "label=$label")
        if ($LASTEXITCODE -ne 0 -or $owned.Count -ne 1 -or -not $container.StartsWith($owned[0])) {
            throw 'Refusing cleanup without disposable container ownership'
        }
        & docker --host $endpoint rm --force $container | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'Disposable PostgreSQL cleanup failed' }
        $left = @(& docker --host $endpoint ps -aq --filter "label=$label")
        if ($LASTEXITCODE -ne 0 -or $left.Count) { throw 'Disposable PostgreSQL still present' }
        'POSTGRES_FIXTURE_CLEANUP=PASS'
    }
}

"PHASE3B_PREFLIGHT_TESTS_PASSED=$passed"
