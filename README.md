TUTORIAL: GIT DGP - ASSISTENTE INTELIGENTE DE GIT & GITHUB (PYSIDE6)
===============================================================================

## 📋 Sumário
1. [ESTRUTURA DO PROJETO](#1-estrutura-do-projeto)
2. [COMO GERAR O EXECUTÁVEL (.EXE) EM OUTRAS MÁQUINAS](#2-como-gerar-o-executável-exe-em-outras-máquinas)
3. [COMO USAR A INTERFACE GRÁFICA E O GERENCIADOR DE .GITIGNORE](#3-como-usar-a-interface-gráfica-e-o-gerenciador-de-gitignore)
4. [INSTALAÇÃO E ATUALIZAÇÃO VIA PIP](#4-instalação-e-atualização-via-pip)
5. [GUIA PRÁTICO DE COMANDOS GIT](#5-guia-prático-de-comandos-git)

---------------------------------------------------------
## 1. ESTRUTURA DO PROJETO
---------------------------------------------------------
```
git_dgp/
    ├── gerar_exe.bat       # Script automático para gerar o executável (.exe)
    ├── git_dgp.bat         # Atalho para rodar via Python
    ├── git_dgp/
    │   ├── __init__.py
    │   ├── __main__.py
    │   └── gui.py          # Aplicação gráfica PySide6
    ├── pyproject.toml      # Configuração do pacote Python
    ├── requirements.txt    # Dependências do projeto
    ├── .gitignore          # Arquivos ignorados pelo Git (inclui venv, build, dist, .exe)
    └── README.md
```

---------------------------------------------------------
## 2. COMO GERAR O EXECUTÁVEL (.EXE) EM OUTRAS MÁQUINAS
---------------------------------------------------------
Como o GitHub possui um limite rígido de **100 MB** por arquivo (e o `git_dgp.exe` possui cerca de 237 MB), o executável compilado **não** é versionado no repositório.

Para gerar o `git_dgp.exe` na raiz do projeto em qualquer máquina nova:
1. Clone o repositório ou baixe a pasta do projeto.
2. Dê dois cliques no arquivo **`gerar_exe.bat`**.
3. O script irá instalar automaticamente as dependências, compilar o executável via PyInstaller e colocá-lo na raiz como **`git_dgp.exe`**.

---------------------------------------------------------
## 3. COMO USAR A INTERFACE GRÁFICA E O GERENCIADOR DE .GITIGNORE
---------------------------------------------------------
Execute o programa (`git_dgp.exe` ou `python -m git_dgp`).

A interface gráfica possui as seguintes abas:
- **🚀 Operações Git:** Criar repositório no GitHub, clonar, envio seguro (`git add`, `git commit` com data/hora, `pull --rebase`, `push`), envio forçado (`--force`), atualização e novas branches.
- **📊 Utilitários Git:** Status, logs resumidos/completos, reflog, branches, remotes, reset, limpeza de cache e histórico.
- **⚙️ Configurações:** Configuração global do `user.name` e `user.email` do Git.
- **📁 Arquivos & .gitignore:** **Novo recurso** para visualizar todos os arquivos e pastas da pasta atual com caixas de seleção, permitindo escolher o que será ignorado pelo Git e atualizar o arquivo `.gitignore` com um clique.

---------------------------------------------------------
## 4. INSTALAÇÃO E ATUALIZAÇÃO VIA PIP
---------------------------------------------------------
Para instalar a ferramenta globalmente via pip:
```bash
pip install git+https://github.com/davigopi/git_dgp.git
```

Para atualizar:
```bash
pip install --upgrade --no-cache-dir git+https://github.com/davigopi/git_dgp.git
```

---------------------------------------------------------
## 5. GUIA PRÁTICO DE COMANDOS GIT
---------------------------------------------------------
- **Inicializar:** `git init`
- **Adicionar:** `git add .`
- **Commit:** `git commit -m "mensagem"`
- **Enviar:** `git push -u origin main`
- **Atualizar:** `git pull --rebase origin main`
- **Status:** `git status`
- **Logs:** `git log --oneline`
