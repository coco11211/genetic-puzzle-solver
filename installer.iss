; Inno Setup Script for Genetic Puzzle Solver - Windows 11
; Download Inno Setup from: https://jrsoftware.org/isdl.php

#define MyAppName "Genetic Puzzle Solver"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Genetic Algorithm Research Team"
#define MyAppURL "https://github.com/yourusername/genetic-puzzle-solver"
#define MyAppExeName "genetic-solver-gui.exe"
#define MyAppCLIName "genetic-solver.exe"

[Setup]
; App information
AppId={{8F5A1D2B-3C4E-4F5A-9B6C-7D8E9F0A1B2C}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
AllowNoIcons=yes
LicenseFile=LICENSE
InfoBeforeFile=README.md
OutputDir=installer
OutputBaseFilename=GeneticPuzzleSolver-{#MyAppVersion}-Win11-Setup
SetupIconFile=resources\app_icon.ico
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
MinVersion=10.0.22000
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1; Check: not IsAdminInstallMode

[Files]
; GUI Application
Source: "dist\genetic-solver-gui\*"; DestDir: "{app}\gui"; Flags: ignoreversion recursesubdirs createallsubdirs
; CLI Application
Source: "dist\genetic-solver-cli\*"; DestDir: "{app}\cli"; Flags: ignoreversion recursesubdirs createallsubdirs
; Documentation
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "LICENSE"; DestDir: "{app}"; Flags: ignoreversion
Source: "WINDOWS11_GUIDE.md"; DestDir: "{app}"; Flags: ignoreversion
; Examples
Source: "examples\*"; DestDir: "{app}\examples"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
; Start Menu
Name: "{group}\{#MyAppName}"; Filename: "{app}\gui\{#MyAppExeName}"
Name: "{group}\{#MyAppName} CLI"; Filename: "{app}\cli\{#MyAppCLIName}"
Name: "{group}\Examples"; Filename: "{app}\examples"
Name: "{group}\Documentation"; Filename: "{app}\README.md"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
; Desktop
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\gui\{#MyAppExeName}"; Tasks: desktopicon
; Quick Launch
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\{#MyAppName}"; Filename: "{app}\gui\{#MyAppExeName}"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\gui\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[Code]
function InitializeSetup(): Boolean;
begin
  Result := True;
  // Check Windows 11
  if not (GetWindowsVersion >= $0A00000) then
  begin
    if MsgBox('This application is optimized for Windows 11.' + #13#10 +
              'It may work on Windows 10, but some features might not be available.' + #13#10 + #13#10 +
              'Do you want to continue?', mbConfirmation, MB_YESNO) = IDNO then
    begin
      Result := False;
    end;
  end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    // Add to PATH (optional)
    // RegWriteStringValue(HKEY_CURRENT_USER, 'Environment', 'PATH', ExpandConstant('{app}\cli;') + GetEnv('PATH'));
  end;
end;

function GetUninstallString: string;
var
  sUnInstPath: string;
  sUnInstallString: String;
begin
  Result := '';
  sUnInstPath := ExpandConstant('Software\Microsoft\Windows\CurrentVersion\Uninstall\{{8F5A1D2B-3C4E-4F5A-9B6C-7D8E9F0A1B2C}_is1');
  sUnInstallString := '';
  if not RegQueryStringValue(HKLM, sUnInstPath, 'UninstallString', sUnInstallString) then
    RegQueryStringValue(HKCU, sUnInstPath, 'UninstallString', sUnInstallString);
  Result := sUnInstallString;
end;

function IsUpgrade: Boolean;
begin
  Result := (GetUninstallString <> '');
end;

function InitializeUninstall(): Boolean;
begin
  Result := True;
end;
