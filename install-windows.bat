@echo off
REM SPDX-License-Identifier: CC0-1.0
setlocal
REM Copies reviewed TTF files to the current user's Fonts folder.
REM Delayed expansion stays off so filenames containing ! remain intact.
REM Existing destination files are never overwritten.

if not defined LOCALAPPDATA (
    echo Error: LOCALAPPDATA is not available for this user.
    exit /b 1
)

set "SCRIPT_DIR=%~dp0"
set "FONT_SOURCE_DIR=%SCRIPT_DIR%fonts"
set "FONT_DIR=%LOCALAPPDATA%\Microsoft\Windows\Fonts"

if not exist "%FONT_SOURCE_DIR%\" (
    echo Error: font directory not found: "%FONT_SOURCE_DIR%"
    exit /b 1
)
if not exist "%FONT_DIR%\" (
    mkdir "%FONT_DIR%"
    if errorlevel 1 (
        echo Error: could not create the user Fonts directory.
        exit /b 1
    )
)

echo Source: "%FONT_SOURCE_DIR%"
echo Target: "%FONT_DIR%"
echo Verify font licenses before use; this copies all reviewed fonts.
echo Copying fonts. This may take a while...

set "copied=0"
set "failed=0"
set "alreadyPresent=0"
set "duplicateAliasesSkipped=0"
for /R "%FONT_SOURCE_DIR%" %%F in (*.ttf) do if exist "%%~fF" (
    REM Case-only aliases are byte-identical to files in fonts\ and cannot
    REM coexist by basename on Windows, so keep one copy only.
    if /I "%%~dpF"=="%FONT_SOURCE_DIR%\compat-case-variants\" (
        set /a duplicateAliasesSkipped+=1 >nul
    ) else (
        if exist "%FONT_DIR%\%%~nxF" (
            set /a alreadyPresent+=1 >nul
        ) else (
            copy /Y "%%~fF" "%FONT_DIR%\%%~nxF" >nul
            if errorlevel 1 (
                set /a failed+=1 >nul
            ) else (
                set /a copied+=1 >nul
            )
        )
    )
)

echo.
echo New files copied:                  %copied%
echo Existing same-name files kept:    %alreadyPresent%
echo Byte-identical case aliases skipped: %duplicateAliasesSkipped%
echo Failed copy operations:            %failed%
if %failed% GTR 0 exit /b 1

echo Files were copied to the current user's Fonts folder.
echo If a font does not appear, use Windows Settings ^> Personalization ^> Fonts,
echo or install the selected file from that folder, then restart the app.
start "" explorer "%FONT_DIR%"
exit /b 0
