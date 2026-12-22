@echo off
cd /d "%~dp0"
for /f "delims=" %%i in ('python -c "import importlib.util, os; spec = importlib.util.find_spec('PySide6'); print(os.path.join(spec.submodule_search_locations[0], 'plugins') if spec and spec.submodule_search_locations else '')"') do set "QT_PLUGIN_PATH=%%i"
python -m git_dgp
pause
