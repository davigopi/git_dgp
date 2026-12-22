@echo off
chcp 65001 >nul

:: 1. Nome do executavel baseado no nome da pasta atual
for %%I in (.) do set PROG_NAME=%%~nxI

echo ==========================================
echo    GERADOR AUTOMATICO: %PROG_NAME%.exe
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

echo [3/4] Compilando executavel com git_dgp.spec...
python -m PyInstaller --clean git_dgp.spec

echo [4/4] Limpando arquivos temporarios...
if exist "dist\git_dgp.exe" (
    copy /Y "dist\git_dgp.exe" "git_dgp.exe" >nul
    rmdir /s /q build >nul 2>&1
    rmdir /s /q dist >nul 2>&1
    
    echo.
    echo ==========================================
    echo SUCESSO! Executavel gerado: git_dgp.exe
    echo ==========================================
) else (
    echo.
    echo [ERRO] Falha ao gerar o executavel em dist\
)

pause
