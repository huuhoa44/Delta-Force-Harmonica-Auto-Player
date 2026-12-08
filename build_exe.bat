@echo off
chcp 65001 >nul
echo ========================================================
echo   Building DeltaForceHarmonica.exe (with UAC Admin)
echo ========================================================
python -m pip install --upgrade pip pyinstaller -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Khong cai dat duoc thu vien can thiet.
    pause
    exit /b 1
)
python -m PyInstaller --noconfirm --clean --onefile --uac-admin --name DeltaForceHarmonica DeltaForceHarmonica.py
if errorlevel 1 (
    echo [ERROR] Dong goi PyInstaller that bai.
    pause
    exit /b 1
)
copy /Y config.json dist\config.json >nul
echo.
echo [OK] Hoan tat! File EXE va config.json nam trong thu muc: dist\
pause
