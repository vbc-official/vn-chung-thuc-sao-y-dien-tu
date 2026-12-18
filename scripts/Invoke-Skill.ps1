<#
.SYNOPSIS
PowerShell runner for standalone skill repository vn-chung-thuc-sao-y-dien-tu.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/vn-chung-thuc-sao-y-dien-tu'
)

$ErrorActionPreference = 'Stop'
$SkillId = '505'
$SkillSlug = 'vn-chung-thuc-sao-y-dien-tu'
$RepoUrl = 'https://github.com/vbc-official/vn-chung-thuc-sao-y-dien-tu.git'

$RequiredInputs = @(
    @{ Field = 'Loại giấy tờ gốc'; Detail = 'ĐKKD, CCCD, văn bằng, giấy chứng nhận quyền sở hữu hoặc dự thảo hợp đồng.' },
    @{ Field = 'Mục đích sử dụng'; Detail = 'Nộp hồ sơ trực tuyến DVC hay giao dịch dân sự/kinh tế.' }
)
$Checklist = @(
    'Kiểm tra đủ điều kiện bản chính và chọn đúng hình thức chứng thực',
    'Lưu giữ file PDF chứng thực điện tử nguyên vẹn hash chữ ký số'
)

$WorkflowSteps = @(
    @{ Step = 'Kiểm tra tính hợp lệ của bản chính'; Actions = @('Xác minh bản chính còn nguyên vẹn, không tẩy xóa, đủ dấu và chữ ký hợp lệ.', 'Phân biệt trường hợp chứng thực điện tử tại UBND/Phòng Tư pháp với sao y nội bộ theo NĐ 30/2020.') },
    @{ Step = 'Thực hiện chứng thực điện tử hoặc công chứng'; Actions = @('Đặt lịch hẹn trên Cổng DVC hoặc mang bản chính đến bộ phận Một cửa để scan và ký số bản sao điện tử.', 'Đối với hợp đồng công chứng: chuẩn bị đủ giấy tờ nhân thân, giấy tờ tài sản và dự thảo hợp đồng A4.') }
)
$Rules = @(
    'Bản sao điện tử được chứng thực từ bản chính có giá trị sử dụng thay cho bản chính trong mọi giao dịch điện tử.',
    'Sao y nội bộ theo NĐ 30/2020: ghi ''SAO Y'', tên cơ quan, số/ký hiệu sao và đóng dấu ở trang cuối hoặc góc phải trang đầu.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng'
            Category = 'Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
