param([Parameter(Mandatory)][string]$Slicer)

$ErrorActionPreference = 'Stop'
$release = $PSScriptRoot
$parts = (Get-Content -LiteralPath (Join-Path $release 'mesh-validation.json') -Raw | ConvertFrom-Json).parts
$temporary = Join-Path ([IO.Path]::GetTempPath()) ('smartwheel-v02-slice-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $temporary | Out-Null
$common = @('--layer-height','0.20','--first-layer-height','0.20','--nozzle-diameter','0.4',
    '--filament-diameter','1.75','--perimeters','3','--fill-density','20%',
    '--support-material-threshold','45','--support-material-contact-distance','0.2','--skirts','0','--threads','2')
try {
    $results = foreach ($part in $parts) {
        $name = [IO.Path]::GetFileNameWithoutExtension($part.file)
        $gcode = Join-Path $temporary ($name + '.gcode')
        $source = Join-Path $release $part.file
        $material = if ($part.material -in @('TPU','Flexible material')) { 'TPU' } else { 'PETG' }
        $temperatures = if ($material -eq 'TPU') {
            @('--temperature','225','--bed-temperature','50')
        } else {
            @('--temperature','240','--bed-temperature','80')
        }
        $supportStyle = switch ($name) {
            'carrier' { 'organic' }
            'nano-tray' { 'snug' }
            'tpu-v-tread-band' { 'organic' }
            'wheel-core' { 'organic' }
            'hub-magnet-arm' { 'organic' }
            'motor-snap-cap' { 'organic' }
            default { 'none' }
        }
        $supports = if ($supportStyle -eq 'none') { @() } else {
            @('--support-material','--support-material-style',$supportStyle)
        }
        $messages = & $Slicer --export-gcode --output $gcode @common @temperatures @supports $source 2>&1
        if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $gcode)) {
            throw "Slicing failed for $name. $messages"
        }
        $filamentLine = Select-String -LiteralPath $gcode -Pattern '^; filament used \[mm\] = ([\d.]+)' | Select-Object -Last 1
        $estimateLine = Select-String -LiteralPath $gcode -Pattern '^; estimated printing time \(normal mode\) = (.+)' | Select-Object -Last 1
        if (-not $filamentLine -or [double]$filamentLine.Matches[0].Groups[1].Value -le 0) {
            throw "No positive extrusion estimate for $name."
        }
        [ordered]@{
            file = $part.file
            sha256 = $part.sha256
            material = $material
            support_style = $supportStyle
            filament_mm = [double]$filamentLine.Matches[0].Groups[1].Value
            estimated_time = if ($estimateLine) { $estimateLine.Matches[0].Groups[1].Value } else { $null }
            slicer_warnings = @($messages | Where-Object { "$_" -match 'warning' } | ForEach-Object { "$_" })
        }
    }
    [ordered]@{
        scope = 'Local PrusaSlicer prototype screen. X3D supplier settings and physical fit are unverified.'
        slicer_version = ((& $Slicer --help | Select-Object -First 1) -join '')
        nozzle_mm = 0.4
        layer_mm = 0.20
        parts = @($results)
    } | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $release 'slice-validation.json') -Encoding utf8
} finally {
    Get-ChildItem -LiteralPath $temporary -File | ForEach-Object { Remove-Item -LiteralPath $_.FullName }
    Remove-Item -LiteralPath $temporary
}
