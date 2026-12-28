[CmdletBinding()]
param([switch]$SmokeTest)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
$Stage = Join-Path $Root 'stage'
if (Test-Path $Stage) { throw 'Remove the previous stage folder before building.' }
if (-not (Test-Path 'app/comedy.json') -or -not (Test-Path 'app/logo.png')) { throw 'Required source assets are missing.' }
New-Item -ItemType Directory $Stage,"$Stage\runtime","$Stage\app","$Stage\runtime\Lib\site-packages" | Out-Null
$zip = "$Stage\python.zip"
Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip' -OutFile $zip
if ((Get-FileHash $zip -Algorithm SHA256).Hash.ToLowerInvariant() -ne '009d6bf7e3b2ddca3d784fa09f90fe54336d5b60f0e0f305c37f400bf83cfd3b') { throw 'Python runtime checksum mismatch' }
Expand-Archive $zip "$Stage\runtime"
Remove-Item $zip
# Only these exact wheel versions and binary hashes are accepted; no source distributions.
python -m pip install --only-binary=:all: --require-hashes --no-compile --target "$Stage\runtime\Lib\site-packages" -r requirements-win-x64.lock
if ($LASTEXITCODE -ne 0) { throw 'Pinned dependency install failed' }
@('python311.zip','.','Lib\site-packages','..\app','import site') | Set-Content "$Stage\runtime\python311._pth" -Encoding ascii
Copy-Item app\* "$Stage\app" -Recurse
Copy-Item Notices "$Stage\app\Notices" -Recurse
Copy-Item LICENSE,NOTICE.md,PRIVACY.md,SECURITY.md,SIGNING.md "$Stage\app\Notices"
& "$Stage\runtime\python.exe" -c "import PySide6.QtWidgets,pygame,mido,rtmidi,comtypes,pycaw,psutil; import updater; print('Runtime imports passed')"
if ($LASTEXITCODE -ne 0) { throw 'Runtime dependency smoke test failed' }
if ($SmokeTest) {
  $old = $env:LOCALAPPDATA
  $env:LOCALAPPDATA = Join-Path $Stage 'fixture-profile'
  $env:QT_QPA_PLATFORM = 'offscreen'
  & "$Stage\runtime\python.exe" tests\gui_smoke.py "$Stage\app"
  if ($LASTEXITCODE -ne 0) { throw 'Application smoke test failed' }
  $env:LOCALAPPDATA = $old
  Remove-Item "$Stage\fixture-profile" -Recurse -Force
}
$stagePath = (Resolve-Path $Stage).Path
$removals = [System.Collections.Generic.List[string]]::new()
Get-ChildItem "$Stage\app","$Stage\runtime" -File -Recurse | ForEach-Object {
  $relative = $_.FullName.Substring($stagePath.Length + 1)
  if ($relative -match '["$\r\n]') { throw 'Unexpected installer path' }
  $removals.Add('  Delete "$INSTDIR\' + $relative + '"')
}
Get-ChildItem "$Stage\app","$Stage\runtime" -Directory -Recurse | Sort-Object { $_.FullName.Length } -Descending | ForEach-Object {
  $relative = $_.FullName.Substring($stagePath.Length + 1)
  $removals.Add('  RMDir "$INSTDIR\' + $relative + '"')
}
$removals.Add('  RMDir "$INSTDIR\app"')
$removals.Add('  RMDir "$INSTDIR\runtime"')
$removals | Set-Content packaging\remove-staged-files.nsh -Encoding UTF8
$nsis = "${env:ProgramFiles(x86)}\NSIS\makensis.exe"
if (-not (Test-Path $nsis)) { throw 'Install official NSIS 3.10 before building' }
$nsisVersion = & $nsis /VERSION
if ($LASTEXITCODE -ne 0 -or "$nsisVersion".Trim() -ne 'v3.10') { throw 'Expected NSIS v3.10' }
New-Item -ItemType Directory -Force dist | Out-Null
& $nsis /V3 packaging\installer.nsi
if ($LASTEXITCODE -ne 0) { throw 'NSIS package build failed' }
Get-FileHash dist\*.exe -Algorithm SHA256
