# -*- coding: utf-8 -*-
"""
===============================================================================
  GERADOR AUTOMATICO DE EXECUTAVEL (.EXE) - GERAR_EXE_PY_DGP.PY
===============================================================================
"""

import os
import sys
import subprocess
import glob
from pathlib import Path

def main():
    # 1. Obter o nome da pasta atual como nome do executável
    current_dir = Path.cwd()
    prog_name = current_dir.name

    # 2. Detectar script principal terminado em _dgp.py (excluindo a própria ferramenta)
    main_script = ""
    all_dgp_files = list(current_dir.glob("*_dgp.py")) + list(current_dir.glob("**/*_dgp.py"))
    dgp_files = [f for f in all_dgp_files if f.resolve() != Path(__file__).resolve()]
    if dgp_files:
        main_script = str(dgp_files[0].relative_to(current_dir))
    else:
        main_script = "git_dgp.py"

    print("==========================================")
    print(f"   GERADOR AUTOMATICO: {prog_name}.exe")
    print("==========================================")
    print(f"  Nome do executavel: {prog_name}.exe")
    print(f"  Script principal:   {main_script}")
    print("==========================================")
    print()

    resp = input("Deseja continuar com esse arquivo? [S / n / X (Sair)]: ").strip().lower()

    if resp == 'x':
        print("Operacao cancelada pelo usuario.")
        sys.exit(0)
    elif resp == 'n':
        new_script = input("Digite o novo nome do script principal: ").strip()
        if new_script:
            main_script = new_script

    print()
    print("[1/4] Verificando Python e ferramentas...")
    try:
        subprocess.run(["python", "--version"], check=True, capture_output=True)
    except Exception:
        print("[ERRO] Python nao encontrado ou nao adicionado ao PATH!")
        input("Pressione Enter para sair...")
        sys.exit(1)

    subprocess.run(["python", "-m", "pip", "install", "--upgrade", "pip"], capture_output=True)
    subprocess.run(["python", "-m", "pip", "install", "pyinstaller", "PySide6"], capture_output=True)

    print("[2/4] Verificando dependencias (requirements.txt)...")
    req_file = current_dir / "requirements.txt"
    if req_file.exists():
        print("Instalando dependencias do requirements.txt...")
        subprocess.run(["python", "-m", "pip", "install", "-r", "requirements.txt"], capture_output=True)
    else:
        print("Sem requirements.txt. Pulando...")

    print("[3/4] Compilando executavel...")
    spec_file = current_dir / f"{prog_name}.spec"
    if spec_file.exists():
        cmd = ["python", "-m", "PyInstaller", "--clean", f"{prog_name}.spec"]
    else:
        icon_files = list(current_dir.glob("*.ico"))
        icon_param = f"--icon={icon_files[0].name}" if icon_files else ""
        cmd = ["python", "-m", "PyInstaller", "--name", prog_name, "--onefile", "--noconsole", "--clean"]
        if icon_param:
            cmd.append(icon_param)
        cmd.append(main_script)

    res = subprocess.run(cmd)
    if res.returncode != 0:
        print("[ERRO] Falha ao compilar com PyInstaller!")
        input("Pressione Enter para sair...")
        sys.exit(1)

    print("[4/4] Copiando e limpando arquivos temporarios...")
    dist_exe = current_dir / "dist" / f"{prog_name}.exe"
    target_exe = current_dir / f"{prog_name}.exe"

    if dist_exe.exists():
        if target_exe.exists():
            try:
                target_exe.unlink()
            except Exception:
                pass
        import shutil
        shutil.copy(str(dist_exe), str(target_exe))

        # Limpar build e dist
        for folder in ["build", "dist"]:
            folder_path = current_dir / folder
            if folder_path.exists():
                shutil.rmtree(folder_path, ignore_errors=True)

        print()
        print("==========================================")
        print(f" SUCESSO! Executavel gerado: {prog_name}.exe")
        print("==========================================")
    else:
        print()
        print("[ERRO] O executavel nao foi encontrado em dist\\")

    input("Pressione Enter para continuar...")

if __name__ == "__main__":
    main()
