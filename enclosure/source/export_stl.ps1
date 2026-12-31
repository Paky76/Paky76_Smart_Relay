# Requires OpenSCAD executable on PATH. Source remains the single source of dimensions.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$parts = @('controller_base','controller_lid','relay_base','relay_lid','bridge','fit_controller','fit_relay')
New-Item -ItemType Directory -Force (Join-Path $root 'STL') | Out-Null
foreach ($part in $parts) {
    $out = Join-Path (Join-Path $root 'STL') ($part + '.stl')
    $source = Join-Path $PSScriptRoot 'Smart_Relay_Enclosure.scad'
    # Windows PowerShell native argument quoting preserved via Start-Process.
    $arguments = '-o "' + $out + '" -D "part=\"' + $part + '\"" "' + $source + '"'
    $p = Start-Process -FilePath 'openscad' -ArgumentList $arguments -Wait -PassThru -NoNewWindow
    if ($p.ExitCode -ne 0) { throw "OpenSCAD export failed: $part" }
}
