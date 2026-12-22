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
python -m PyInstaller --name="git_dgp" --onefile --noconsole --clean --icon="git_dgp.ico" git_dgp/gui.py

echo [3/3] Copiando e limpando arquivos temporarios...
if exist "dist\git_dgp.exe" (
    copy /Y "dist\git_dgp.exe" "git_dgp.exe"
    echo Limpando pastas temporarias (_git_dgp, build, dist)...
    rmdir /s /q _git_dgp
    rmdir /s /q build
    rmdir /s /q dist
    del /f /q *.spec
    echo.
    echo ==========================================
    echo SUCESSO: EXECUTAVEL GERADO E LIMPEZA CONCLUIDA!
    echo ==========================================
) else (
    echo.
    echo ERRO: O executavel nao foi encontrado em dist\
)
pause
