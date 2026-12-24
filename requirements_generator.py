from pathlib import Path
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parent
REQUIREMENTS = ROOT / "requirements.txt"
PYPROJECT = ROOT / "pyproject.toml"

def get_pacotes_install():
    # Pega pacotes instalados via Git do pip freeze
    out_freeze = subprocess.check_output([sys.executable, "-m", "pip", "freeze"], text=True)
    git_packages = {
        line.split(" @ ")[0].strip().lower(): line.strip()
        for line in out_freeze.splitlines()
        if "@ git+" in line
    }
    return git_packages


def install_pipreqs()-> None:
    # Instala o pipreqs caso não esteja instalado
    try:
        import pipreqs
    except ImportError:
        print("pipreqs não encontrado. Instalando...")
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "pipreqs"],
            check=True
        )
        print("pipreqs instalado com sucesso!")

def location_pipreqs():
    # Localiza o executavel do pipreqs na pasta da venv / Python
    install_pipreqs()
    python_dir = Path(sys.executable).parent
    if sys.platform == "win32":
        pipreqs_exe = python_dir / "Scripts" / "pipreqs.exe"
        if not pipreqs_exe.exists():
            pipreqs_exe = python_dir / "pipreqs.exe"
    else:
        pipreqs_exe = python_dir / "pipreqs"
        if not pipreqs_exe.exists():
            pipreqs_exe = python_dir / "bin" / "pipreqs"

    if not pipreqs_exe.exists():
        pipreqs_path = shutil.which("pipreqs")
        if pipreqs_path:
            pipreqs_exe = Path(pipreqs_path)
        else:
            raise FileNotFoundError(f"Executável do pipreqs não encontrado: {pipreqs_exe}")

    subprocess.run([str(pipreqs_exe), str(ROOT), "--force"], check=True)

def process_depend() -> None:
    # Processa e mescla as dependencias
    if REQUIREMENTS.exists():
        lines = REQUIREMENTS.read_text(encoding="utf-8").splitlines()
        reqs = {}
        for line in lines:
            if line.strip() and not line.startswith("#"):
                pkg_name = line.split("==")[0].strip().lower()
                reqs[pkg_name] = line.strip()
        # Sobrescreve com as versoes Git
        reqs.update(get_pacotes_install())
        # Salva ordenado
        REQUIREMENTS.write_text("\n".join(sorted(reqs.values())) + "\n", encoding="utf-8")
        print("requirements.txt gerado e mesclado com sucesso!")

def update_depend() -> None:
    # Atualiza o dependencies do pyproject.toml
    if PYPROJECT.exists():
        requirements = REQUIREMENTS.read_text(encoding="utf-8").splitlines()
        dependencies = []
        for line in requirements:
            line = line.strip()
            if line and not line.startswith("#"):
                dependencies.append(
                    f'    "{line}",'
                )
        pyproject = PYPROJECT.read_text(encoding="utf-8")
        start = pyproject.find("dependencies = [")
        if start != -1:
            end = pyproject.find("]", start)
            if end != -1:
                dependencies_block = (
                    "dependencies = [\n"
                    + "\n".join(dependencies)
                    + "\n]"
                )
                pyproject = (
                    pyproject[:start]
                    + dependencies_block
                    + pyproject[end + 1:]
                )
                PYPROJECT.write_text(pyproject, encoding="utf-8")
                print("pyproject.toml atualizado com sucesso!")

if __name__ == '__main__':
    location_pipreqs()
    process_depend()
    update_depend()
