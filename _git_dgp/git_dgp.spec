# -*- mode: python ; coding: utf-8 -*-
import os
import importlib.util
from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs

datas = []
binaries = []
hiddenimports = ['PySide6.QtCore', 'PySide6.QtGui', 'PySide6.QtWidgets', 'shiboken6']

# Incluir o ícone no pacote
ico_path = Path(SPECPATH).parent / 'git_dgp.ico'
if ico_path.exists():
    datas.append((str(ico_path), '.'))

datas += collect_data_files('PySide6')
binaries += collect_dynamic_libs('PySide6')
binaries += collect_dynamic_libs('shiboken6')

# Coletar plugins e support do PySide6 explicitamente
try:
    spec = importlib.util.find_spec('PySide6')
    if spec and spec.submodule_search_locations:
        pyside_path = Path(spec.submodule_search_locations[0])
        plugins_path = pyside_path / 'plugins'
        if plugins_path.exists():
            datas.append((str(plugins_path), 'PySide6/plugins'))
        support_path = pyside_path / 'support'
        if support_path.exists():
            datas.append((str(support_path), 'PySide6/support'))
except Exception as e:
    print(f"Aviso ao coletar PySide6 support/plugins: {e}")

# Coletar shiboken6 explicitamente
try:
    spec_shib = importlib.util.find_spec('shiboken6')
    if spec_shib and spec_shib.submodule_search_locations:
        shib_path = Path(spec_shib.submodule_search_locations[0])
        datas.append((str(shib_path), 'shiboken6'))
except Exception as e:
    print(f"Aviso ao coletar shiboken6: {e}")

a = Analysis(
    ['../launcher.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='git_dgp',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['C:/administrador/script_automacao/git_dgp/git_dgp.ico'],
)
