[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Sketch,
    [ValidateSet('atmega328', 'atmega328old')][string]$Processor = 'atmega328old',
    [switch]$Upload,
    [ValidatePattern('^COM[1-9][0-9]*$')][string]$Port,
    [string]$ArduinoCli = 'C:\Program Files\Arduino IDE\resources\app\lib\backend\resources\arduino-cli.exe'
)

$ErrorActionPreference = 'Stop'
if ($Upload -and !$Port) { throw 'Specify the Nano COM port with -Port.' }
$source = Get-Item -LiteralPath $Sketch
if ($source.PSIsContainer -or $source.Extension -ne '.ino') { throw 'Select an Arduino .ino file.' }
$board = "arduino:avr:nano:cpu=$Processor"

if ($Upload) {
    $portsJson = & $ArduinoCli board list --format json
    if ($LASTEXITCODE -ne 0) { throw "Board detection failed ($LASTEXITCODE)." }
    $addresses = ($portsJson | ConvertFrom-Json).detected_ports.port.address
    if ($Port -notin $addresses) { throw "Arduino CLI did not detect $Port." }
}

$work = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N'))
$project = Join-Path $work 'SmartWheelDemo'
$build = Join-Path $work 'build'
New-Item -ItemType Directory -Path $project | Out-Null
try {
    Copy-Item -LiteralPath $source.FullName -Destination (Join-Path $project 'SmartWheelDemo.ino')
    & $ArduinoCli compile --fqbn $board --output-dir $build $project
    if ($LASTEXITCODE -ne 0) { throw "Compile failed ($LASTEXITCODE)." }
    if ($Upload) {
        $confirm = Read-Host "Disconnect motor power, verify $Port is the intended Nano, then type UPLOAD"
        if ($confirm -cne 'UPLOAD') { return }
        & $ArduinoCli upload --fqbn $board --port $Port --input-dir $build $project
        if ($LASTEXITCODE -ne 0) { throw "Upload failed ($LASTEXITCODE)." }
    }
} finally {
    $tempRoot = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
    $resolvedWork = (Resolve-Path -LiteralPath $work).Path
    if ($resolvedWork.StartsWith($tempRoot, [StringComparison]::OrdinalIgnoreCase)) {
        Remove-Item -LiteralPath $resolvedWork -Recurse -Force
    }
}
