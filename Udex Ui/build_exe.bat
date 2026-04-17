"@echo off
echo ================================
echo   UDEX UI - Building .exe File
echo ================================
echo.

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Creating .exe file...
pyinstaller --onefile --windowed --name \"UDEX_UI\" udex_ui.py

echo.
echo ================================
echo   Build Complete!
echo ================================
echo.
echo Your .exe file is located at:
echo dist\UDEX_UI.exe
echo.
echo You can now run it by double-clicking!
echo.
pause
"