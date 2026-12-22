@echo off
chcp 65001 >nul
echo ==========================================
echo    GERADOR DO EXECUTAVEL - GIT DGP
echo ==========================================
cd /d "%~dp0"

echo [1/3] Verificando e instalando dependencias...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo [2/3] Compilando executavel com PyInstaller...
python -m PyInstaller _git_dgp/git_dgp.spec

echo [3/3] Copiando executavel para a raiz...
if exist "dist\git_dgp.exe" (
    copy /Y "dist\git_dgp.exe" "git_dgp.exe"
    echo.
    echo ==========================================
    echo ✅ EXECUTAVEL GERADO COM SUCESSO: git_dgp.exe
    echo ==========================================
) else (
    echo.
    echo ❌ ERRO: O executavel nao foi encontrado em dist\
)
pause
