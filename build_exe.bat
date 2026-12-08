@echo off
chcp 65001 >nul
set VERSION=v1.1.0
echo ====================================================================
echo   Building DeltaForceHarmonica.exe (%VERSION% - UAC Admin enabled)
echo ====================================================================
python -m pip install --upgrade pip pyinstaller -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Khong cai dat duoc thu vien Python can thiet.
    pause
    exit /b 1
)

python -m PyInstaller --noconfirm --clean --onefile --uac-admin --name DeltaForceHarmonica DeltaForceHarmonica.py
if errorlevel 1 (
    echo [ERROR] Dong goi PyInstaller that bai.
    pause
    exit /b 1
)

if exist release_pkg rmdir /s /q release_pkg
mkdir release_pkg\DeltaForceHarmonica
copy /Y dist\DeltaForceHarmonica.exe release_pkg\DeltaForceHarmonica\ >nul
copy /Y config.json release_pkg\DeltaForceHarmonica\ >nul
copy /Y README.md release_pkg\DeltaForceHarmonica\ >nul
copy /Y PROMPT_AI_THEM_BAI_HAT.txt release_pkg\DeltaForceHarmonica\ >nul
copy /Y config.json dist\config.json >nul

python -c "import zipfile, pathlib; z = zipfile.ZipFile('release_pkg/DeltaForceHarmonica-%VERSION%-Windows.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=9); [z.write(p, f'DeltaForceHarmonica/{p.name}') for p in pathlib.Path('release_pkg/DeltaForceHarmonica').iterdir()]; z.close()"

echo.
echo [OK] Da dong goi thanh cong!
echo   - File EXE le : dist\DeltaForceHarmonica.exe
echo   - Goi Release : release_pkg\DeltaForceHarmonica-%VERSION%-Windows.zip
pause
