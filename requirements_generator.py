from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
REQUIREMENTS = ROOT / "requirements.txt"

# 1. Pega pacotes instalados via Git do pip freeze
out_freeze = subprocess.check_output([sys.executable, "-m", "pip", "freeze"], text=True)
git_packages = {
    line.split(" @ ")[0].strip().lower(): line.strip()
    for line in out_freeze.splitlines()
    if "@ git+" in line
}

# 2. Localiza o executavel do pipreqs na pasta da venv / Python
python_dir = Path(sys.executable).parent
pipreqs_exe = python_dir / "pipreqs.exe" if sys.platform == "win32" else python_dir / "pipreqs"

# Executa o pipreqs
subprocess.run([str(pipreqs_exe), str(ROOT), "--force"], check=True)

# 3. Processa e mescla as dependencias
if REQUIREMENTS.exists():
    lines = REQUIREMENTS.read_text(encoding="utf-8").splitlines()
    reqs = {}

    for line in lines:
        if line.strip() and not line.startswith("#"):
            pkg_name = line.split("==")[0].strip().lower()
            reqs[pkg_name] = line.strip()

    # Sobrescreve com as versoes Git
    reqs.update(git_packages)

    # Salva ordenado
    REQUIREMENTS.write_text("\n".join(sorted(reqs.values())) + "\n", encoding="utf-8")
    print("requirements.txt gerado e mesclado com sucesso!")
