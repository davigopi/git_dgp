TUTORIAL: CRIAR E CENTRALIZAR A BIBLIOTECA E COMANDO CLI (git_dgp)
===============================================================================
## 📋 Sumário
1. [ESTRUTURA DA PASTA DO PROJETO LOCAL](#1-estrutura-da-pasta-do-projeto-local)
2. [PUBLICAR NO GITHUB](#2-publicar-no-github)
3. [INSTALAR E ATUALIZAÇÕES](#3-instalar-e-atualizações)
4. [COMO USAR NOS SEUS PROJETOS](#4-como-usar-nos-seus-projetos)
5. [EXEMPLOS DE CÓDIGO DE COMO UTILIZAR](#5-exemplos-de-código-de-como-utilizar)

---------------------------------------------------------
## 1. ESTRUTURA DA PASTA DO PROJETO LOCAL
---------------------------------------------------------
Crie uma pasta com o nome git_dgp e coloque os arquivos dentro dela:
```
git_dgp/
    ├── git_dgp.py
    ├── gerar_exe_py_dgp.bat
    ├── git_dgp.spec
    ├── git_dgp.ico
    ├── git_dgp/
    │   ├── __init__.py
    │   ├── __main__.py
    │   └── gui.py
    ├── pyproject.toml
    ├── README.md
    ├── LICENSE
    ├── .gitignore
    ├── .editorconfig
    ├── requirements.txt
    └── CHANGELOG.md
```
---------------------------------------------------------
## 2. PUBLICAR NO GITHUB
---------------------------------------------------------
Repositório público ou privado no GitHub com o nome git_dgp.

URL do repositório: https://github.com/davigopi/git_dgp

---------------------------------------------------------
## 3. INSTALAR E ATUALIZAÇÕES
---------------------------------------------------------

Abra o terminal do seu computador, ative o ambiente virtual e, no diretório do repositório git_dgp, execute:

### A) INSTALAR A FERRAMENTA NO COMPUTADOR
```bash
pip install git+https://github.com/davigopi/git_dgp.git
```

### B) ATUALIZAR A FERRAMENTA NO FUTURO

Alterado a versão em `pyproject.toml`:
```bash
pip install --upgrade git+https://github.com/davigopi/git_dgp.git
```
Força a atualização:
```bash
pip install --force-reinstall git+https://github.com/davigopi/git_dgp.git
```
```bash
pip install --upgrade --no-cache-dir git+https://github.com/davigopi/git_dgp.git
```

### C) INSTALAR REQUIREMENTS
```bash
pip install -r venv\\Lib\\site-packages\\git_dgp\\requirements.txt
```

### D) GERAR EXECUTÁVEL (.EXE) AUTOMATICAMENTE
Basta executar o script batch na raiz do projeto:
```cmd
gerar_exe_py_dgp.bat
```
O script irá verificar o Python, instalar dependências, compilar o executável com PyInstaller utilizando o `git_dgp.spec` e limpar os arquivos temporários, gerando o `git_dgp.exe` pronto na raiz.

---------------------------------------------------------
## 4. COMO USAR NOS SEUS PROJETOS
---------------------------------------------------------
- Via importação dentro de scripts Python:
```python
import git_dgp
```
- Via terminal (em qualquer pasta de projeto):
  Basta abrir o terminal na pasta desejada e digitar:
```bash
python -m git_dgp
```
- Via Executável (`git_dgp.exe`):
  Dê dois cliques no executável gerado por `gerar_exe_py_dgp.bat` para abrir a interface gráfica de gerenciamento Git.

---------------------------------------------------------
## CÓDIGO git_dgp
---------------------------------------------------------
Assistente inteligente e interface gráfica em PySide6 para automatizar operações Git, sincronização com o GitHub e gestão de arquivos ignorados (`.gitignore`).

### Problema de Negócio
A complexidade e a repetição de comandos manuais no terminal do Git (add, commit, pull --rebase, push, force-push, gestão de branches e `.gitignore`) em múltiplos projetos causam atrito e erros operacionais.

### Tecnologias Utilizadas
- **Linguagem:** Python 3.11+
- **Frameworks/Libs:** PySide6 (Qt for Python), PyInstaller, Git / GitHub CLI
- **Plataforma:** Windows / Cross-platform

### Funcionalidades Principais
- [x] Interface gráfica moderna e intuitiva para Git.
- [x] Sincronização segura (Add + Commit com data/hora + Pull Rebase + Push).
- [x] Gestão visual de arquivos e pastas para o `.gitignore`.
- [x] Utilitários de histórico, status, logs, branches e reset.
- [x] Gerador automático de executável (`gerar_exe_py_dgp.bat`).


---------------------------------------------------------
## 5. EXEMPLOS DE CÓDIGO DE COMO UTILIZAR
---------------------------------------------------------

### A) Exemplo Básico (Inicialização da Interface Gráfica via Python)
```python
import sys
from PySide6.QtWidgets import QApplication
from git_dgp.gui import GitDgpWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GitDgpWindow()
    window.show()
    sys.exit(app.exec())
```

### B) Exemplo Avançado (Execução de Comandos Git via Worker Thread)
```python
from PySide6.QtCore import QThread, Signal

class CustomGitWorker(QThread):
    output_signal = Signal(str, bool)

    def __init__(self, command, cwd):
        super().__init__()
        self.command = command
        self.cwd = cwd

    def run(self):
        # Execução segura em background de comandos git
        pass
```

### C) Exemplo de Execução CLI / Teste Integrado
```bash
# Executar o módulo via Python
python -m git_dgp

# Gerar o executável automaticamente
gerar_exe_py_dgp.bat
```
