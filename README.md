TUTORIAL: CRIAR E CENTRALIZAR A BIBLIOTECA E INTERFACE GRÁFICA GIT_DGP (PYSIDE6)
===============================================================================
## 📋 Sumário
1. [ESTRUTURA DA PASTA DO PROJETO LOCAL](#1-ESTRUTURA-DA-PASTA-DO-PROJETO-LOCAL)
2. [PUBLICAR NO GITHUB](#2-PUBLICAR-NO-GITHUB)
3. [INSTALAR E ATUALIZAÇÕES](#3-INSTALAR-E-ATUALIZAÇÕES)
4. [COMO USAR NOS SEUS PROJETOS](#4-COMO-USAR-NOS-SEUS-PROJETOS)
5. [EXEMPLOS DE CÓDIGO DE COMO UTILIZAR](#5-EXEMPLOS-DE-CÓDIGO-DE-COMO-UTILIZAR)
6. [UTILITÁRIOS](#UTILITÁRIOS)
7. [GUIA GIT](#GUIA-GIT)
---------------------------------------------------------
## 1. ESTRUTURA DA PASTA DO PROJETO LOCAL
---------------------------------------------------------
Crie uma pasta com o nome git_dgp e coloque os arquivos dentro dela:
```
git_dgp/
    ├── git_dgp.py
    ├── git_dgp_old.py
    ├── pyproject.toml
    ├── README.md
    ├── LICENSE
    ├── .gitignore
    ├── .editorconfig
    ├── requirements-dev.txt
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

Abra o terminal do seu computador, ative o ambiente virtual e, no diretório do repositório git_dgp, execute

### A) INSTALAR A FERRAMENTA NO COMPUTADOR
```bash
pip install git+https://github.com/davigopi/git_dgp.git
```

### B) ATUALIZAR A FERRAMENTA NO FUTURO

Atualizar dependências e versão em pyproject.toml:
```bash
pip install --upgrade git+https://github.com/davigopi/git_dgp.git
```
Força a reinstalação:
```bash
pip install --force-reinstall git+https://github.com/davigopi/git_dgp.git
```
```bash
pip install --upgrade --no-cache-dir git+https://github.com/davigopi/git_dgp.git
```

### C) INSTALAR REQUIREMENTS (PySide6)

```bash
pip install PySide6
```
---------------------------------------------------------

## 4. COMO USAR NOS SEUS PROJETOS
---------------------------------------------------------
- Via Interface Gráfica (PySide6):
  Basta abrir o terminal na pasta desejada e iniciar o assistente gráfico:
```bash
python git_dgp.py
```
A interface gráfica permite:
- Selecionar a pasta de trabalho interativamente.
- Clonar repositórios existentes.
- Fazer Envio Seguro (Pull + Add + Commit Automático com Data/Hora + Push).
- Fazer Envio Forçado (`--force`).
- Atualizar do GitHub (Stash, Commit local ou Hard Reset).
- Criar novos repositórios locais e remotos no GitHub (com `.gitignore` automático).
- Utilitários Git completos (Status, Logs, Reflog, Branches, Remotes, Reset, Remoção de arquivos cacheados e Limpeza de histórico).
- Configurações globais de usuário e e-mail do Git.
- Console integrado com logs de execução em tempo real.

---------------------------------------------------------
## 5. EXEMPLOS DE CÓDIGO DE COMO UTILIZAR
---------------------------------------------------------

### A) Execução da Interface Gráfica (PySide6)
```bash
# Executa a aplicação gráfica principal do Git DGP
python git_dgp.py
```

### B) Versão Anterior (CLI / Script Python Antigo)
```python
# Referência ao script CLI original (mantido em git_dgp_old.py)
# Executado anteriormente via terminal interativo em modo texto
python git_dgp_old.py
```

### C) Exemplo de Verificação de Ambiente via Python
```python
# Verificação simples do Git instalado no sistema
import subprocess

try:
    res = subprocess.run("git --version", shell=True, capture_output=True, text=True, check=True)
    print("Git instalado:", res.stdout.strip())
except Exception as e:
    print("Git não encontrado:", e)
```
---------------------------------------------------------
# UTILITÁRIOS
---------------------------------------------------------

---------------------------------------------------------
## 1. INSTALAR A FERRAMENTA NO COMPUTADOR
---------------------------------------------------------
Abra qualquer terminal no seu computador e execute:
```
pip install git+https://github.com/davigopi/git_dgp.git
```
---------------------------------------------------------
## 2. ATUALIZAR A FERRAMENTA NO FUTURO
---------------------------------------------------------
Sempre que fizer uma melhoria no script, suba as alterações para o
GitHub e execute o comando abaixo no terminal para atualizar:
```
pip install --force-reinstall git+https://github.com/davigopi/git_dgp.git

```
```

pip install --upgrade --no-cache-dir git+https://github.com/davigopi/git_dgp.git

```
---------------------------------------------------------
## 3. EXECUTAR COMANDO NO PROJETO
---------------------------------------------------------
```
python git_dgp.py
```

---------------------------------------------------------
---------------------------------------------------------

GUIA GIT
=========================================================

OBS:
Este arquivo segue a ordem correta de execução.
Comandos substituídos estão comentados apenas para referência.
```
instalar git: https://git-scm.com/install/windows?utm_source=copilot.com
```

---------------------------------------------------------
## 1) CRIAR REPOSITÓRIO NO GITHUB
--------------------------------------------------------

➔  Vá até github.com
➔  Clique em "New Repository"
➔  Crie com github
➔  NÃO marque README se for subir projeto já existente


---------------------------------------------------------
## 2) CRIAR .gitignore (ANTES DO PRIMEIRO COMMIT)
---------------------------------------------------------

➔  Criar arquivo .gitignore na raiz

➔  Exemplo de conteúdo:
➔  venv/
➔  __pycache__/
➔  *.pyc
➔  senha.txt

---------------------------------------------------------
## 3) INICIAR REPOSITÓRIO LOCAL
---------------------------------------------------------
➔  Inicializa repositório Git na pasta atual
```
git init
```
➔  Verifica status do repositório
```
git status
```

---------------------------------------------------------
## 4) CONFIGURAÇÃO INICIAL DO GIT (Executar uma vez no PC)
---------------------------------------------------------
➔  Mostra ajuda geral do Git
```
git --help
```
➔  Define o email global
```
git config --global user.email "user@gmail.com"
```
➔  Define o nome global
```
git config --global user.name "user_github"
```
➔  Define 'main' como branch padrão ao usar git init
```
git config --global init.defaultBranch main
```

---------------------------------------------------------
## 5) ADICIONAR ARQUIVOS
---------------------------------------------------------
➔  Adiciona todos os arquivos
```
git add .
```
➔  Adiciona arquivo específico
```
git add "nome do arquivo completo.txt"
```
➔  Remove pasta do controle de versão caso já tenha sido adicionada
```
git rm --cached -r nome_pasta
```

---------------------------------------------------------
## 6) FAZER COMMIT INICIAL
---------------------------------------------------------
➔  Cria o primeiro commit
```
git commit -m "Initial commit"
```

---------------------------------------------------------
## 7) CONFIGURAR REPOSITÓRIO REMOTO (ORIGIN)
---------------------------------------------------------
➔  Verifica se já existe remoto configurado
```
git remote -v
```
➔  Se não existe remoto. Adiciona repositório remoto.
```
git remote add origin https://github.com/user_github/nome_do_projeto.git
```
➔  Se já existe remoto. Altera repositório remoto.
```
git remote set-url origin https://github.com/user_github/nome_do_projeto.git
```
➔  Remove remoto existente
```
git remote remove origin
```
➔  Renomeia remoto
```
git remote rename origin old-origin
```
➔  Remover repositório remoto.
```
git filter-repo --path administrador/ --invert-paths
```

---------------------------------------------------------
## 8) GARANTIR BRANCH PRINCIPAL
---------------------------------------------------------

➔  Verifica branches locais
```
git branch
```
➔  Renomeia branch atual para main (garantia)
```
git branch -M main
```
➔  NÃO necessário se init.defaultBranch já estiver como main
```
git checkout -b main
```



---------------------------------------------------------
## 9) ENVIAR PARA O GITHUB
---------------------------------------------------------
➔  Envia branch pela primeira vez e define upstream
```
git push -u origin main
```
➔  Substituído por: git push -u origin main (faz a mesma função)
```
git push --set-upstream origin main
```
➔  Envia commits futuros
```
git push

```

---------------------------------------------------------
## 10) CLONAR REPOSITÓRIO EXISTENTE (ALTERNATIVA)
---------------------------------------------------------
➔  Clona repositório remoto existente
```
git clone https://github.com/user_github/nome_do_projeto.git
```
➔  se utilizar não precisa rodar git init nem git remote add origin, porque o clone já traz tudo configurado.
```
git clone
```


---------------------------------------------------------
## 11) COMANDOS DE VERIFICAÇÃO
---------------------------------------------------------
➔  Mostra estado atual
```
git status
```
➔  Lista branches
```
git branch
```
➔  Lista remotos
```
git remote -v
```
➔  Histórico completo
```
git log
```
➔  Histórico resumido
```
git log --oneline
```
➔  Histórico detalhado (inclusive commits apagados)
```
git reflog
```


---------------------------------------------------------
## 12) TRABALHANDO COM BRANCHES
---------------------------------------------------------
➔  Cria nova branch
```
git branch nome_da_branch
```
➔  Muda para branch existente
```
git checkout nome_da_branch
```
➔  Cria e já muda para nova branch
```
git checkout -b nova_branch
```
➔  Mescla branch especificada na branch atual
```
git merge nome_da_branch
```

---------------------------------------------------------
## 13) RESETAR COMMITS
---------------------------------------------------------
➔  Volta para commit específico e descarta alterações
```
git reset --hard HASH
```
➔  Volta para último commit
```
git reset --hard HEAD
```
➔  Remove últimos 2 commits mantendo alterações nos arquivos
```
git reset --soft HEAD~2
```


---------------------------------------------------------
## 14) REVERTER COMMITS (MANTENDO HISTÓRICO)
---------------------------------------------------------
➔  Reverte último commit
```
git revert HEAD
```
➔  Reverte commit específico
```
git revert HASH
```
➔  Cancela processo de revert
```
git revert --abort
```


---------------------------------------------------------
## 15) PROBLEMAS COM PUSH
---------------------------------------------------------
➔  Verifica arquivos pendentes
```
git status
```
➔  Garante que está na branch main
```
git branch -M main
```
➔  Confirma se o remoto está correto
```
git remote -v
```
➔  Faz push inicial se necessário
```
git push -u origin main
```


---------------------------------------------------------
## 16) SITUAÇÕES ESPECIAIS (CUIDADO)
---------------------------------------------------------
➔  Força envio ignorando histórico remoto (CUIDADO)
```
git push -u origin main --force
```
➔  Junta históricos diferentes quando há conflito inicial
```
git pull origin main --allow-unrelated-histories
```


---------------------------------------------------------
---------------------------------------------------------
