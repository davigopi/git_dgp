import sys
import os
from pathlib import Path

if sys.platform == "win32":
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
        if hasattr(os, "add_dll_directory"):
            try:
                os.add_dll_directory(str(base_path))
                os.add_dll_directory(str(base_path / "PySide6"))
                os.add_dll_directory(str(base_path / "shiboken6"))
            except Exception:
                pass
    else:
        import site
        search_paths = list(site.getsitepackages())
        user_site = site.getusersitepackages()
        if user_site:
            search_paths.append(user_site)
        
        for sp in search_paths:
            base_path = Path(sp)
            candidates = [
                base_path / "PySide6",
                base_path / "shiboken6",
                base_path / "Lib" / "site-packages" / "PySide6",
                base_path / "Lib" / "site-packages" / "shiboken6"
            ]
            for cand in candidates:
                if cand.exists() and hasattr(os, "add_dll_directory"):
                    try:
                        os.add_dll_directory(str(cand))
                    except Exception:
                        pass

from .gui import GitDgpWindow, main

__all__ = ["GitDgpWindow", "main"]
