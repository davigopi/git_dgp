@echo off
chcp 65001 >nul
title GERADOR DE EXECUTAVEL - GIT DGP
color 0A

echo ==========================================
echo    GERADOR AUTOMATICO DE EXECUTAVEL (.EXE)
echo ==========================================
cd /d "%~dp0"

:: 1. Verificar se o Python esta instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [ERRO] Python nao encontrado! Instale o Python e adicione ao PATH.
    pause
    exit /b
)

echo [1/4] Verificando e instalando ferramentas (pip / PyInstaller / PySide6)...
python -m pip install --upgrade pip >nul 2>&1
python -m pip install pyinstaller PySide6 >nul 2>&1

:: 2. Verificar dependencias adicionais (se houver requirements.txt)
if exist "requirements.txt" (
    echo [2/4] Instalando dependencias do requirements.txt...
    python -m pip install -r requirements.txt
) else (
    echo [2/4] Nenhum requirements.txt encontrado. Pulando instalacao extra.
)

echo [3/4] Compilando o executavel com PyInstaller...
python -m PyInstaller --name="git_dgp" --onefile --noconsole --clean --icon="git_dgp.ico" git_dgp/gui.py

echo [4/4] Finalizando e limpando arquivos temporarios...
if exist "dist\git_dgp.exe" (
    copy /Y "dist\git_dgp.exe" "git_dgp.exe" >nul
    echo Removendo pastas temporarias de compilacao...
    rmdir /s /q _git_dgp >nul 2>&1
    rmdir /s /q build >nul 2>&1
    rmdir /s /q dist >nul 2>&1
    del /f /q *.spec >nul 2>&1
    
    echo.
    echo ==========================================
    echo SUCESSO! Executavel gerado na raiz: git_dgp.exe
    echo ==========================================
) else (
    color 0C
    echo.
    echo [ERRO] Falha ao gerar o executavel em dist\
)

pause
