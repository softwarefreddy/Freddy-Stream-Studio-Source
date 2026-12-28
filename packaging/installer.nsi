Unicode true
Name "Freddy Stream Studio Source Candidate"
OutFile "..\dist\Freddy-Stream-Studio-Source-Candidate.exe"
InstallDir "$LOCALAPPDATA\Programs\Freddy Stream Studio Source Candidate"
RequestExecutionLevel user
SetCompressor /SOLID lzma
!include "MUI2.nsh"
!define MUI_ICON "setup.ico"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "English"

Section "Application"
  SetShellVarContext current
  StrCmp "$INSTDIR" "$LOCALAPPDATA\Programs\Freddy Stream Studio Source Candidate" 0 wrongpath
  Goto correctpath
  wrongpath:
  MessageBox MB_ICONSTOP "The source candidate uses its own isolated installation path. Custom paths are not supported yet."
  Abort
  correctpath:
  IfFileExists "$INSTDIR\*.*" 0 new
  IfFileExists "$INSTDIR\freddy-source-candidate.marker" owned
  MessageBox MB_ICONSTOP "This folder already contains unrelated files. No changes made."
  Abort
  new:
  CreateDirectory "$INSTDIR"
  FileOpen $0 "$INSTDIR\freddy-source-candidate.marker" w
  FileWrite $0 "Freddy Stream Studio source candidate"
  FileClose $0
  owned:
  SetOutPath "$INSTDIR\runtime"
  File /r "..\stage\runtime\*.*"
  SetOutPath "$INSTDIR\app"
  File /r "..\stage\app\*.*"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  CreateDirectory "$SMPROGRAMS\Freddy Stream Studio Source Candidate"
  CreateShortCut "$SMPROGRAMS\Freddy Stream Studio Source Candidate\Freddy Stream Studio.lnk" "$INSTDIR\runtime\pythonw.exe" '"$INSTDIR\app\launch.pyw"' "$INSTDIR\app\logo.ico"
  CreateShortCut "$SMPROGRAMS\Freddy Stream Studio Source Candidate\Uninstall.lnk" "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\FreddyStreamStudioSourceCandidate" "DisplayName" "Freddy Stream Studio (Source Candidate)"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\FreddyStreamStudioSourceCandidate" "UninstallString" '$\"$INSTDIR\Uninstall.exe$\"'
SectionEnd

Section "Uninstall"
  SetShellVarContext current
  StrCmp "$INSTDIR" "$LOCALAPPDATA\Programs\Freddy Stream Studio Source Candidate" 0 stop
  IfFileExists "$INSTDIR\freddy-source-candidate.marker" 0 stop
  Delete "$SMPROGRAMS\Freddy Stream Studio Source Candidate\Freddy Stream Studio.lnk"
  Delete "$SMPROGRAMS\Freddy Stream Studio Source Candidate\Uninstall.lnk"
  RMDir "$SMPROGRAMS\Freddy Stream Studio Source Candidate"
  ; Preserve user data and any unrecognised contents.
  !include "remove-staged-files.nsh"
  Delete "$INSTDIR\Uninstall.exe"
  Delete "$INSTDIR\freddy-source-candidate.marker"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\FreddyStreamStudioSourceCandidate"
  Goto done
  stop:
  MessageBox MB_ICONSTOP "This is not a verified source-candidate installation."
  Abort
  done:
SectionEnd
