@echo off
chcp 65001 >nul
echo ==========================================
echo    GERADOR DO EXECUTAVEL - GIT DGP
echo ==========================================
cd /d "%~dp0"

echo [1/3] Verificando e instalando dependencias...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo [2/3] Limpando cache e compilando executavel...
python -m PyInstaller --clean _git_dgp/git_dgp.spec

echo [3/3] Copiando executavel para a raiz...
if exist "dist\git_dgp.exe" goto success
goto error

:success
copy /Y "dist\git_dgp.exe" "git_dgp.exe"
echo.
echo ==========================================
echo SUCESSO: EXECUTAVEL GERADO: git_dgp.exe
echo ==========================================
goto end

:error
echo.
echo ERRO: O executavel nao foi encontrado em dist\

:end
pause
