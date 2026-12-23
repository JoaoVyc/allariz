@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul || (echo Falta o Python. Instale em https://www.python.org/downloads/ e tente de novo.& pause & exit /b 1)
py -c "import PIL" 2>nul || py -m pip install pillow
rem Para abrir as fotos .heic do iPhone.
py -c "import pillow_heif" 2>nul || py -m pip install pillow-heif
cls
py organizar.py && start "" index.html
echo.
pause
