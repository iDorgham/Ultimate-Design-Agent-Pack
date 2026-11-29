@echo off
setlocal EnableExtensions EnableDelayedExpansion
set "ROOT=%~dp0"
set "TARGET=%CD%"
set "DRY_RUN=0"
set "FORCE=0"
set "NO_SKILLS=0"
:parse
if "%~1"=="" goto parsed
if /I "%~1"=="--dir" (if "%~2"=="" (echo ERROR: --dir requires a path.& exit /b 2) else (set "TARGET=%~2"& shift& shift& goto parse))
if /I "%~1"=="--dry-run" (set "DRY_RUN=1"& shift& goto parse)
if /I "%~1"=="--force" (set "FORCE=1"& shift& goto parse)
if /I "%~1"=="--no-skills" (set "NO_SKILLS=1"& shift& goto parse)
if /I "%~1"=="--help" (echo Usage: install.bat [--dir PATH] [--dry-run] [--force] [--no-skills]& exit /b 0)
echo ERROR: Unknown option %~1
exit /b 2
:parsed
if not exist "%TARGET%\" (echo ERROR: Target directory does not exist: %TARGET%& exit /b 1)
if not exist "%ROOT%MANIFEST.json" (echo ERROR: Missing MANIFEST.json& exit /b 1)
set /a COPIED=0
set /a SKIPPED=0
echo.
echo Hermes Design Agent installer
echo Target: %TARGET%
if "%DRY_RUN%"=="1" (echo Mode: DRY RUN) else (echo Mode: INSTALL)
echo.
call :group commands .commands "brand-master.md logo-pro.md palette-pro.md visual-system.md ui-selector.md audit.md"
if errorlevel 1 exit /b 1
call :group workflows .workflows "logo-design-leon-lin.md ui-ux-professional.md complete-branding-project.md social-media-automation.md website-redesign.md"
if errorlevel 1 exit /b 1
call :group knowledge-base .skills\knowledge-base "video-references.md master-skill-index.md ui-library-decision-tree.md anti-slop-ban-list.md"
if errorlevel 1 exit /b 1
call :group tutorials .skills\tutorials "how-to-use-cook.md how-to-use-impeccable.md how-to-use-taste-skill.md"
if errorlevel 1 exit /b 1
echo.
echo External skills: package names are unverified; verify before installation.
if "%NO_SKILLS%"=="1" (echo   Skill listing suppressed by --no-skills) else (
  echo   @cook                 npx skills@latest add TODO/VERIFY-cook [needs verification]
  echo   @taste-skill          npx skills@latest add TODO/VERIFY-taste-skill [needs verification]
  echo   @impeccable           npx skills@latest add TODO/VERIFY-impeccable [needs verification]
  echo   @pick-ui-library      npx skills@latest add TODO/VERIFY-pick-ui-library [needs verification]
  echo   @fontpool             npx skills@latest add TODO/VERIFY-fontpool [needs verification]
  echo   @algorithmic-art      npx skills@latest add TODO/VERIFY-algorithmic-art [needs verification]
  echo   @designer-skills      npx skills@latest add TODO/VERIFY-designer-skills [needs verification]
  echo   @webapp-testing       npx skills@latest add TODO/VERIFY-webapp-testing [needs verification]
  echo   @scrollcraft          npx skills@latest add TODO/VERIFY-scrollcraft [needs verification]
)
echo.
echo Summary
echo -------
echo Files planned/copied: %COPIED%
echo Files skipped:        %SKIPPED%
echo Skills to review:     9
if "%DRY_RUN%"=="1" echo Dry run complete; no files or directories were created.
exit /b 0
:group
set "SOURCE=%~1"
set "DESTREL=%~2"
set "NAMES=%~3"
for %%F in (!NAMES!) do (
  call :copyone "!SOURCE!" "!DESTREL!" "%%~F"
  if errorlevel 1 exit /b 1
)
exit /b 0
:copyone
set "SRC=%ROOT%%~1\%~3"
set "DEST=%TARGET%\%~2\%~3"
if not exist "%SRC%" (echo ERROR: Missing source %SRC%& exit /b 1)
if exist "%DEST%" if "%FORCE%"=="0" (echo SKIP   %DEST% (exists; use --force to back up and replace)& set /a SKIPPED+=1& exit /b 0)
if "%DRY_RUN%"=="1" (echo PLAN   %DEST%& set /a COPIED+=1& exit /b 0)
for %%D in ("%TARGET%\%~2") do if not exist "%%~D\" mkdir "%%~D"
if exist "%DEST%" (
  for /f "tokens=1-3 delims=/:. " %%a in ("%date% %time%") do set "STAMP=%%c%%a%%b%%d%%e"
  copy /y "%DEST%" "%DEST%.bak.!STAMP!" >nul
  if errorlevel 1 (echo ERROR: Backup failed for %DEST%& exit /b 1)
  echo BACKUP %DEST%.bak.!STAMP!
)
copy /y "%SRC%" "%DEST%" >nul
if errorlevel 1 (echo ERROR: Copy failed for %DEST%& exit /b 1)
echo COPY   %DEST%
set /a COPIED+=1
exit /b 0
