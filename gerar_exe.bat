@echo off
chcp 65001 >nul

:: 1. Nome do executavel baseado no nome da pasta atual
for %%I in (.) do set PROG_NAME=%%~nxI

:: 2. Detectar script principal
set MAIN_SCRIPT=
if exist "launcher.py" set MAIN_SCRIPT=launcher.py
if "%MAIN_SCRIPT%"=="" if exist "git_dgp\gui.py" set MAIN_SCRIPT=git_dgp\gui.py
if "%MAIN_SCRIPT%"=="" for %%f in (*_dgp.py) do set MAIN_SCRIPT=%%f

if "%MAIN_SCRIPT%"=="" (
    echo [ERRO] Nenhum script principal encontrado!
    pause
    exit /b
)

:: 3. Detectar icone
set ICON_PARAM=
for %%i in (*.ico) do set ICON_PARAM=--icon=%%i

echo ==========================================
echo    GERADOR AUTOMATICO: %PROG_NAME%.exe
echo    Origem: %MAIN_SCRIPT%
echo ==========================================
cd /d "%~dp0"

echo [1/4] Verificando Python e ferramentas...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python nao encontrado!
    pause
    exit /b
)
python -m pip install --upgrade pip >nul 2>&1
python -m pip install pyinstaller PySide6 >nul 2>&1

if exist "requirements.txt" (
    echo [2/4] Instalando dependencias...
    python -m pip install -r requirements.txt >nul 2>&1
) else (
    echo [2/4] Sem requirements.txt. Pulando...
)

echo [3/4] Compilando executavel...
python -m PyInstaller --name="%PROG_NAME%" --onefile --noconsole --clean %ICON_PARAM% "%MAIN_SCRIPT%"

echo [4/4] Limpando arquivos temporarios...
if exist "dist\%PROG_NAME%.exe" (
    copy /Y "dist\%PROG_NAME%.exe" "%PROG_NAME%.exe" >nul
    rmdir /s /q _git_dgp >nul 2>&1
    rmdir /s /q build >nul 2>&1
    rmdir /s /q dist >nul 2>&1
    del /f /q *.spec >nul 2>&1
    
    echo.
    echo ==========================================
    echo SUCESSO! Executavel gerado: %PROG_NAME%.exe
    echo ==========================================
) else (
    echo.
    echo [ERRO] Falha ao gerar o executavel!
)

pause
