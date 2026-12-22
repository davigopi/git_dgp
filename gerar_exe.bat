@echo off
chcp 65001 >nul

:: 1. Nome do executavel baseado no nome da pasta atual
for %%I in (.) do set PROG_NAME=%%~nxI

:: 2. Detectar script principal terminado em _dgp.py
set MAIN_SCRIPT=
for %%f in (*_dgp.py) do set MAIN_SCRIPT=%%f
if "%MAIN_SCRIPT%"=="" for /r %%f in (*_dgp.py) do set MAIN_SCRIPT=%%f

if "%MAIN_SCRIPT%"=="" (
    set MAIN_SCRIPT=main.py
)

:prompt
cls
echo ==========================================
echo    GERADOR AUTOMATICO: %PROG_NAME%.exe
echo ==========================================
echo  Nome do executavel: %PROG_NAME%.exe
echo  Script principal:   %MAIN_SCRIPT%
echo ==========================================
echo.
echo Deseja continuar ou alterar o script?
echo [1] Continuar e gerar o executavel
echo [2] Digitar outro nome de script
echo [3] Cancelar / Sair
echo.
set /p opt=Escolha uma opcao (1-3) [1]: 

if "%opt%"=="2" (
    set /p MAIN_SCRIPT=Digite o novo nome do script principal: 
    goto prompt
)
if "%opt%"=="3" (
    echo Operacao cancelada pelo usuario.
    pause
    exit /b
)

:: 3. Detectar icone
set ICON_PARAM=
for %%i in (*.ico) do set ICON_PARAM=--icon=%%i

echo.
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
