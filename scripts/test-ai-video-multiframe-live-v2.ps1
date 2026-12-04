[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$launcherPath = Join-Path $PSScriptRoot 'run-ai-video-multiframe-live-v2.ps1'
$tokens = $null
$parseErrors = $null
$launcherAst = [System.Management.Automation.Language.Parser]::ParseFile(
    $launcherPath, [ref]$tokens, [ref]$parseErrors)
if ($parseErrors.Count) { throw 'The v2 launcher could not be parsed.' }

# Load only validators and the local receipt writer. The launcher body must
# never run in this suite, even if an authorization check regresses.
foreach ($name in 'Assert-V2LaunchMode', 'Assert-V2OwnerApproval', 'Assert-V2Receipt', 'Save-V2NewJson') {
    $definition = $launcherAst.Find({
        param($node)
        $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $node.Name -ceq $name
    }, $false)
    if (-not $definition) { throw "Missing launcher validator $name" }
    . ([scriptblock]::Create($definition.Extent.Text))
}

$testsPassed = 0
function Assert-True([bool]$Condition, [string]$Label) {
    if (-not $Condition) { throw "FAILED: $Label" }
}
function Expect-Rejection([scriptblock]$Action, [string]$MessagePattern, [string]$Label) {
    try { & $Action } catch {
        Assert-True ($_.Exception.Message -match $MessagePattern) $Label
        return
    }
    throw "FAILED: $Label accepted"
}
function Run-Test([string]$Label, [scriptblock]$Action) {
    & $Action
    $script:testsPassed++
    Write-Output "PASS $Label"
}
function Get-ParameterDefault([string]$Name) {
    $parameter = @($launcherAst.ParamBlock.Parameters | Where-Object { $_.Name.VariablePath.UserPath -ceq $Name })
    if ($parameter.Count -ne 1) { throw "Missing launcher parameter $Name" }
    $parameter[0].DefaultValue.SafeGetValue()
}

Run-Test 'launcher defaults to a fake success rehearsal' {
    Assert-True ((Get-ParameterDefault 'Mode') -ceq 'Fake') 'fake mode default'
    Assert-True ((Get-ParameterDefault 'Scenario') -ceq 'success') 'success scenario default'
    Assert-V2LaunchMode Fake success ''
}
Run-Test 'live requires explicit approval and the ordinary success scenario' {
    Expect-Rejection { Assert-V2LaunchMode Live success '' } 'approval|phê duyệt' 'missing owner approval'
    Expect-Rejection { Assert-V2LaunchMode Live partial-f1 'synthetic-owner.json' } 'approval|scenario|fake|rehearsal|success' 'fake scenario in live mode'
}
Run-Test 'fake rejects any live approval argument' {
    Expect-Rejection { Assert-V2LaunchMode Fake success 'synthetic-owner.json' } 'approval|phê duyệt' 'approval in fake mode'
}
Run-Test 'receipt verification can run only with fake transport' {
    Assert-V2LaunchMode Fake success '' -VerifyLiveReceipts
    Expect-Rejection { Assert-V2LaunchMode Live success 'synthetic-owner.json' -VerifyLiveReceipts } 'requires fake mode' 'live rehearsal switch'
    Expect-Rejection { Assert-V2LaunchMode Fake success 'synthetic-owner.json' -VerifyLiveReceipts } 'must not receive live approval' 'rehearsal with live approval'
}
Run-Test 'launcher enforces authorization before its first command with side effects' {
    $entrypoint = $launcherAst.Find({
        param($node)
        $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $node.Name -ceq 'Invoke-V2Acceptance'
    }, $false)
    Assert-True ($null -ne $entrypoint) 'entrypoint present'
    $commands = @($entrypoint.Body.FindAll({
        param($node)
        $node -is [System.Management.Automation.Language.CommandAst]
    }, $false) | Sort-Object { $_.Extent.StartOffset })
    Assert-True ($commands.Count -gt 0 -and $commands[0].GetCommandName() -ceq 'Assert-V2LaunchMode') 'mode gate before fixture, credential and Docker operations'
}

Run-Test 'live receipt loop works in the dot-sourced Django launcher scope' {
    $entrypoint = $launcherAst.Find({
        param($node)
        $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $node.Name -ceq 'Invoke-V2Acceptance'
    }, $false)
    $receiptLoop = $entrypoint.Body.Find({
        param($node)
        $node -is [System.Management.Automation.Language.ForEachStatementAst] -and $node.Condition.Extent.Text -match 'fake-\*'
    }, $false)
    Assert-True ($null -ne $receiptLoop) 'production receipt loop found'

    # Use the same dot-source chain as Invoke-V2Acceptance. Its typed
    # parameters have to be in the scope that executes the actual loop.
    . (Join-Path $PSScriptRoot '../.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/common.ps1')
    Assert-True ((Get-Variable Check -Scope Local).Value -is [switch]) 'Django switch is bound in the receipt scope'

    $stage = Join-Path ([IO.Path]::GetTempPath()) "hustlytasker-v2-receipt-$([guid]::NewGuid().ToString('N'))"
    $priorPath = Join-Path $stage 'fake-synthetic'
    $wrapperPath = Join-Path $priorPath 'wrapper.json'
    $kind = 'groq-video-multiframe-live-v2'
    $hashes = @{launcher_sha256=('a' * 64)}
    $verifiedCases = @{}
    # ACL enforcement and real receipt IO are exercised by the isolated launcher.
    function Assert-Private([string]$Path) {
        Assert-True ($Path -ceq $priorPath) 'only reads the synthetic fixture directory'
    }
    function Read-PrivateJson([string]$Path) {
        Get-Content -LiteralPath $Path -Raw -Encoding UTF8 | ConvertFrom-Json
    }
    try {
        New-Item -ItemType Directory -Path $stage | Out-Null
        New-Item -ItemType Directory -Path $priorPath | Out-Null
        Save-V2NewJson $wrapperPath @{
            window_kind=$kind; mode='fake'; status='PASS'; cleanup='PASS'; worker=@{exit=0}
            development_unchanged=$true; live_latch_unchanged=$true; artifacts=$hashes; scenario='success'
        }
        . ([scriptblock]::Create($receiptLoop.Extent.Text))
        Assert-True ($verifiedCases.Count -eq 1 -and $verifiedCases['success']) 'receipt matched the current launcher hash'
        Assert-True ((Get-Variable Check -Scope Local).Value -is [switch] -and -not $Check) 'Django switch is undisturbed'
    } finally {
        foreach ($path in $wrapperPath,$priorPath,$stage) {
            if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path }
        }
    }
}

function ConvertTo-JsonObject([System.Collections.IDictionary]$Values) {
    $Values | ConvertTo-Json -Depth 5 -Compress | ConvertFrom-Json
}

$artifactHashes = [ordered]@{
    fixture_sha256 = ('a' * 64)
    guard_sha256 = ('b' * 64)
    runner_sha256 = ('c' * 64)
    launcher_sha256 = ('d' * 64)
    input_sha256 = ('e' * 64)
}
function New-ApprovalValues {
    $fields = [ordered]@{
        status='OWNER_APPROVED_CONTROLLED_LIVE_V2'; window_kind='groq-video-multiframe-live-v2'
        api_budget_usd='0'; owner_approved=$true; free_tier_confirmed=$true; model_access_confirmed=$true
        quota_confirmed=$true; no_concurrent_usage_confirmed=$true
        model_vision='qwen/qwen3.8-27b'; model_synthesis='openai/gpt-oss-120b'
        max_vision_requests=3; max_synthesis_requests=1; min_spacing_seconds=61; max_reserved_tokens=18944
        runtime_tpm=6000; vision_daily_tokens=13824; synthesis_daily_tokens=5120
        shared_daily_tokens=18944; shared_daily_requests=4; vision_minute_tokens=4608; synthesis_minute_tokens=5120
    }
    foreach ($key in $artifactHashes.Keys) { $fields[$key] = $artifactHashes[$key] }
    $fields
}
function Assert-ApprovalFieldRejection([string]$Field, $Value) {
    $fields = New-ApprovalValues
    $fields[$Field] = $Value
    Expect-Rejection { Assert-V2OwnerApproval (ConvertTo-JsonObject $fields) $artifactHashes } ([regex]::Escape($Field)) "$Field refused"
}

Run-Test 'approval accepts exactly the declared synthetic v2 scope' {
    Assert-V2OwnerApproval (ConvertTo-JsonObject (New-ApprovalValues)) $artifactHashes
}
Run-Test 'approval refuses the legacy window and additional or absent fields' {
    Assert-ApprovalFieldRejection window_kind 'groq-video-multiframe-live-v1'
    $fields = New-ApprovalValues
    $fields['surplus'] = $true
    Expect-Rejection { Assert-V2OwnerApproval (ConvertTo-JsonObject $fields) $artifactHashes } 'fields mismatch' 'unexpected approval field'
    $fields.Remove('surplus')
    $fields.Remove('owner_approved')
    Expect-Rejection { Assert-V2OwnerApproval (ConvertTo-JsonObject $fields) $artifactHashes } 'fields mismatch' 'missing owner approval field'
}
Run-Test 'every consent flag requires explicit boolean true' {
    foreach ($key in 'owner_approved','free_tier_confirmed','model_access_confirmed','quota_confirmed','no_concurrent_usage_confirmed') {
        Assert-ApprovalFieldRejection $key $false
        Assert-ApprovalFieldRejection $key 'true'
    }
}
Run-Test 'model and current reservation cannot change' {
    Assert-ApprovalFieldRejection model_vision 'qwen/other'
    Assert-ApprovalFieldRejection model_synthesis 'openai/other'
    Assert-ApprovalFieldRejection api_budget_usd 0
    Assert-ApprovalFieldRejection api_budget_usd '0.01'
    Assert-ApprovalFieldRejection max_vision_requests 4
    Assert-ApprovalFieldRejection max_synthesis_requests 2
    Assert-ApprovalFieldRejection min_spacing_seconds 60
    Assert-ApprovalFieldRejection max_reserved_tokens 18945
    Assert-ApprovalFieldRejection runtime_tpm 6001
}
Run-Test 'all daily and per-minute quotas must have proof of sufficient capacity' {
    $quotas = [ordered]@{
        vision_daily_tokens=13824; synthesis_daily_tokens=5120; shared_daily_tokens=18944
        shared_daily_requests=4; vision_minute_tokens=4608; synthesis_minute_tokens=5120
    }
    foreach ($key in $quotas.Keys) {
        Assert-ApprovalFieldRejection $key ($quotas[$key] - 1)
        Assert-ApprovalFieldRejection $key ([string]$quotas[$key])
    }
}
Run-Test 'approval pins every source and fixture SHA-256 to the launch artifacts' {
    foreach ($key in $artifactHashes.Keys) { Assert-ApprovalFieldRejection $key ('f' * 64) }
    $missingHash = @{}
    foreach ($key in $artifactHashes.Keys) { $missingHash[$key] = $artifactHashes[$key] }
    $missingHash.Remove('input_sha256')
    Expect-Rejection { Assert-V2OwnerApproval (ConvertTo-JsonObject (New-ApprovalValues)) $missingHash } 'artifact hash missing' 'invalid launch artifact pin'
}

$runId = 'a' * 32
function New-RehearsalReceipt([string]$Scenario, [string]$Status, [string[]]$Outcomes, [int]$Reservation) {
    $slots = 'F1','F2','F3','text'
    $attempts = @(for ($index=0; $index -lt $Outcomes.Count; $index++) {
        @{slot=$slots[$index]; outcome=$Outcomes[$index]; usage_reconciled=($Outcomes[$index] -notin 'terminal_error','synthesis')}
    })
    ConvertTo-JsonObject ([ordered]@{
        window_kind='groq-video-multiframe-live-v2'; run_id=$runId; mode='fake'; scenario=$Scenario
        runtime_tpm=6000; status=$Status; egress_isolated=$true; real_provider_requests=0
        fake_dispatch_count=$attempts.Count
        guard=@{attempts=$attempts; attempt_count=$attempts.Count; reserved_tokens=$Reservation; sealed_reason='finished'}
    })
}
Run-Test 'receipt validates complete, partial, without-evidence and terminal fake scopes' {
    Assert-V2Receipt (New-RehearsalReceipt success PASS @('observations','observations','observations','synthesis') 18944) $runId fake success
    Assert-V2Receipt (New-RehearsalReceipt partial-f1 PARTIAL @('no_evidence','observations','observations','synthesis') 18944) $runId fake partial-f1
    Assert-V2Receipt (New-RehearsalReceipt all-empty NO_EVIDENCE @('no_evidence','no_evidence','no_evidence') 13824) $runId fake all-empty
    Assert-V2Receipt (New-RehearsalReceipt malformed EXPECTED_STOP @('content_error','content_error','content_error') 13824) $runId fake malformed
    Assert-V2Receipt (New-RehearsalReceipt timeout EXPECTED_STOP @('terminal_error') 4608) $runId fake timeout
}
Run-Test 'receipt rejects wrong window, mode, scenario, run id or token rate' {
    $changes = @{
        window_kind='groq-video-multiframe-live-v1'; mode='live'; scenario='partial-f1'; run_id=('b' * 32); runtime_tpm=6001
    }
    foreach ($key in $changes.Keys) {
        $result = New-RehearsalReceipt success PASS @('observations','observations','observations','synthesis') 18944
        $result.$key = $changes[$key]
        Expect-Rejection { Assert-V2Receipt $result $runId fake success } 'receipt identity' "wrong receipt $key"
    }
}
Run-Test 'receipt rejects apparent live sends, missing isolation or fake dispatch mismatch' {
    $changes = @{egress_isolated=$false; real_provider_requests=1; fake_dispatch_count=3}
    foreach ($key in $changes.Keys) {
        $result = New-RehearsalReceipt success PASS @('observations','observations','observations','synthesis') 18944
        $result.$key = $changes[$key]
        Expect-Rejection { Assert-V2Receipt $result $runId fake success } 'isolated transport' "unsafe receipt $key"
    }
}
Run-Test 'receipt counters cannot use strings resembling valid numeric values' {
    $result = New-RehearsalReceipt success PASS @('observations','observations','observations','synthesis') 18944
    $result.real_provider_requests = '0'
    Expect-Rejection { Assert-V2Receipt $result $runId fake success } 'counts must be integers' 'string provider count'
    $result.real_provider_requests = 0
    $result.guard.reserved_tokens = '18944'
    Expect-Rejection { Assert-V2Receipt $result $runId fake success } 'counters must be integers' 'string reservation'
}
Run-Test 'receipt rejects wrong sequence and excess or reduced reservation' {
    $result = New-RehearsalReceipt success PASS @('observations','observations','observations','synthesis') 18944
    $result.guard.attempts[0].slot = 'F2'
    Expect-Rejection { Assert-V2Receipt $result $runId fake success } 'rehearsal outcome' 'changed slot order'
    $result.guard.attempts[0].slot = 'F1'
    foreach ($reserve in 18943,18945) {
        $result.guard.reserved_tokens = $reserve
        Expect-Rejection { Assert-V2Receipt $result $runId fake success } 'rehearsal outcome' 'changed total reservation'
    }
}
Run-Test 'receipt rejects synthesis after all frames lack evidence and any send after terminal failure' {
    $extraText = New-RehearsalReceipt all-empty NO_EVIDENCE @('no_evidence','no_evidence','no_evidence','synthesis') 18944
    Expect-Rejection { Assert-V2Receipt $extraText $runId fake all-empty } 'rehearsal outcome' 'all-empty synthesized'
    $extraFrame = New-RehearsalReceipt timeout EXPECTED_STOP @('terminal_error','observations') 9216
    Expect-Rejection { Assert-V2Receipt $extraFrame $runId fake timeout } 'rehearsal outcome' 'terminal replay sent'
}
Run-Test 'creating a new latch cannot overwrite an earlier latch or receipt' {
    $path = Join-Path ([IO.Path]::GetTempPath()) "hustlytasker-v2-latch-$([guid]::NewGuid().ToString('N')).json"
    try {
        Save-V2NewJson $path @{status='synthetic-occupied'}
        $prior = Get-Content -LiteralPath $path -Raw -Encoding UTF8
        Expect-Rejection { Save-V2NewJson $path @{status='synthetic-overwrite'} } 'already exists|cannot create|existe' 'exclusive-create latch'
        Assert-True ((Get-Content -LiteralPath $path -Raw -Encoding UTF8) -ceq $prior) 'latch bytes unchanged'
    } finally {
        if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path }
    }
}

Write-Output "CONTROLLED_LIVE_V2_LAUNCHER_TESTS_PASSED=$testsPassed"
exit 0
