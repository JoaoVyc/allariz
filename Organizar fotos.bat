@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -c "import PIL" 2>nul || py -m pip install pillow
py organizar.py
echo.
pause
