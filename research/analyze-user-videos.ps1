[CmdletBinding()]
param(
    [string[]] $SkipVideoIds = @(),
    [string] $AnalyzerPath = 'C:\Users\User\.manus-desktop\prod\manus-utilities-bin\manus-analyze-video.exe',
    [string] $OutputDirectory = (Join-Path $PSScriptRoot 'videos'),
    [ValidateRange(1, 8)]
    [int] $ThrottleLimit = 3
)

$ErrorActionPreference = 'Stop'

$videoIds = @(
    '_ZSrFN_ayZs', '7eCK9ioNpqU', '7FU98O0JLHs', '85Avki4ihNE',
    'Ad0hBv_VMO0', 'Bu4hShtK7o8', '-bv2xKQzZio', 'DdePLUrzTA4',
    'FtC38UkSVkA', 'GEOmxbCs-c8', 'gwduNjsOaNA', 'gZoU20vZaEQ',
    'hlvKJoi-ffw', 'IbFaY3xFpZM', 'iHepVXGzZbs', 'K8Fwli2qd9A',
    'Ky5fvud8SfA', 'mTkW6RO8moM', 'OvXEvMwiBOg', 'PKfZ1gnVJ44',
    'psUJ14KmwpI', 'QDqjteRiOdI', 'QSNU1_71nLo', 'QUI6Ug4cHnE',
    'vJxRug50KhE', 'VZjC1BsyIl4', 'wtO_5Elp4rs', 'xAbcbrOb6fU',
    'XbMXCRAM0LU', 'ysvJDTNVt2k', 'zsCGS-Yzjnw'
)

if (-not (Test-Path -LiteralPath $AnalyzerPath -PathType Leaf)) {
    throw "Video analyzer not found: $AnalyzerPath. Supply the path with -AnalyzerPath."
}
New-Item -ItemType Directory -Force -Path $OutputDirectory | Out-Null

$prompt = @'
Analyze this design/branding tutorial as a first-hand source for an installable multi-agent design toolkit. Be exhaustive on actionable craft methods, but only report what the video actually shows or says. Return: (1) creator/channel/title if explicitly identifiable; (2) skill, tool, repository, library, install command or config path shown; (3) step-by-step method and quality checks; (4) examples and decision rules; (5) limitations, costs, prerequisites or caveats; (6) short near-verbatim quotes with timestamps only if the analysis can support them. Distinguish spoken/on-screen evidence from interpretation. Do not invent timestamps or features; clearly report access/transcript limitations. End with practical recommendations for an original user-friendly command/workflow. Keep claims about software packages and install commands marked provisional until checked against current official source files.
'@

$pending = @($videoIds | Where-Object { $_ -notin $SkipVideoIds })
$results = [System.Collections.Generic.List[object]]::new()

for ($offset = 0; $offset -lt $pending.Count; $offset += $ThrottleLimit) {
    $end = [Math]::Min($offset + $ThrottleLimit - 1, $pending.Count - 1)
    $batch = @($pending[$offset..$end])
    $jobs = foreach ($videoId in $batch) {
        $videoUrl = "https://www.youtube.com/watch?v=$videoId"
        $outputPath = Join-Path $OutputDirectory "$videoId.md"
        Start-Job -Name "video-$videoId" -ArgumentList $videoUrl, $videoId, $AnalyzerPath, $outputPath, $prompt -ScriptBlock {
            param($Url, $Id, $Executable, $ResultPath, $Instructions)
            try {
                $analysis = & $Executable $Url $Instructions 2>&1 | Out-String
                $exitCode = $LASTEXITCODE
                if ($exitCode -eq 0) {
                    [System.IO.File]::WriteAllText($ResultPath, $analysis, [System.Text.UTF8Encoding]::new($false))
                    [pscustomobject]@{ id = $Id; exit_code = $exitCode; path = $ResultPath; error = '' }
                }
                else {
                    [pscustomobject]@{ id = $Id; exit_code = $exitCode; path = ''; error = $analysis.Trim() }
                }
            }
            catch {
                [pscustomobject]@{ id = $Id; exit_code = 1; path = $ResultPath; error = $_.Exception.Message }
            }
        }
    }

    $null = Wait-Job -Job $jobs
    foreach ($job in $jobs) {
        $jobResult = Receive-Job -Job $job -ErrorAction SilentlyContinue
        if ($jobResult) { $results.Add($jobResult) }
        else { $results.Add([pscustomobject]@{ id = ($job.Name -replace '^video-', ''); exit_code = 1; path = ''; error = 'No result was returned by the analyzer process.' }) }
        Remove-Job -Job $job -Force -ErrorAction SilentlyContinue
    }
    $batchIds = $batch -join ', '
    Write-Host "Finished batch: $batchIds"
}

$results | Sort-Object id | Format-Table -AutoSize
$failed = @($results | Where-Object { $_.exit_code -ne 0 })
Write-Host "Completed: $($results.Count - $failed.Count); failed: $($failed.Count); skipped: $($videoIds.Count - $pending.Count)."
if ($failed.Count -gt 0) { exit 1 }
