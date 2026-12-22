import sys
import os
from pathlib import Path

if getattr(sys, "frozen", False):
    base_path = Path(sys._MEIPASS)
    if hasattr(os, "add_dll_directory"):
        try:
            os.add_dll_directory(str(base_path))
            os.add_dll_directory(str(base_path / "PySide6"))
            os.add_dll_directory(str(base_path / "shiboken6"))
        except Exception:
            pass

from git_dgp.gui import main

if __name__ == "__main__":
    main()
