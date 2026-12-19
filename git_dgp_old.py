# -*- coding: utf-8 -*-
"""
===============================================================================
  GIT AUTO HELPER - Assistente Interativo de Git e GitHub (Python & React Native)
===============================================================================
  Desenvolvido para automatizar e simplificar o uso do Git e GitHub.
  Inclui suporte para criação de repositórios via GitHub CLI (gh),
  commits automáticos com data/hora completa, clonagem, push/pull e utilitários.
===============================================================================
"""

import subprocess
import os
import sys
import time
from datetime import datetime
from pathlib import Path
import shutil



def print_header(title):
    os.system('cls')
    print("=" * 60)
    print(f"  {title.upper()}")
    print("_" * 60)
    print(' ' * 52 + "Sair [x]")


def run_command(command, show_output=True, capture=False, verbose=True, time_seep=0):
    """
    Executa um comando no terminal com suporte a feedback visual.
    """
    if verbose and show_output:
        text = f"⛏️  {command}"
        text = text.ljust(70)
        for i in range(1, 0, -1):
            text_print = text +  '| ⏳ ' + str(i) + ' seg.'
            print(f'\r{text_print}', end='')
            time.sleep(1)
        print(f'\r{text}', end='| ')

    try:
        if capture:
            result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            return result.stdout.strip()
        else:
            result = subprocess.run(command, shell=True, check=True)
            time.sleep(time_seep)
            return True
    except subprocess.CalledProcessError as e:
        if show_output and e.stderr:
            print(f"\n[ERRO] Falha ao executar: {command}")
            print(f"Detalhes do erro:\n{e.stderr.strip()}")
        time.sleep(5)
        return False

def check_git_installed():
    """Verifica se o Git está instalado no sistema."""
    if not run_command("git --version", show_output=False, capture=True, verbose=False):
        print("\n[X] ERRO CRÍTICO: O Git não está instalado ou não está no PATH do sistema.")
        print("    Por favor, instale o Git antes de continuar:")
        print("    https://git-scm.com/install/windows")
        sys.exit(1)

def check_gh_installed():
    """Verifica se o GitHub CLI (gh) está instalado."""
    res = run_command("gh --version", show_output=False, capture=True, verbose=False)
    return bool(res)

def check_gh_authenticated():
    """Verifica se o usuário está autenticado no GitHub CLI."""
    res = run_command("gh auth status", show_output=False, capture=True, verbose=False)
    return bool(res)


def create_gitignore_if_missing():
    """Cria ou atualiza o .gitignore para suportar tanto Python quanto React Native/Node."""
    need_write = False

    if not os.path.exists(".gitignore") or os.path.getsize(".gitignore") == 0:
        need_write = True
    else:
        with open(".gitignore", "r", encoding="utf-8") as f:
            content = f.read()
            if "venv" not in content or "node_modules" not in content:
                need_write = True

    if need_write:
        print("\n📄 Atualizando/Criando arquivo .gitignore...")
        gitignore_content = """# ==========================================
# REGRAS DE PYTHON
# ==========================================
venv/
env/
.env
__pycache__/
*.pyc
*.pyo
senha.txt

# ==========================================
# REGRAS DE REACT NATIVE / NODE / JAVASCRIPT
# ==========================================
node_modules/
.expo/
dist/
web-build/
.bundle/
vendor/bundle/
*.metro-health-check*

android/app/build/
android/.gradle/
ios/Pods/
ios/build/

# ==========================================
# SISTEMA E IDEs
# ==========================================
.DS_Store
Thumbs.db
.vscode/
.idea/
"""
        with open(".gitignore", "w", encoding="utf-8") as f:
            f.write(gitignore_content)
        print("✅ .gitignore configurado com sucesso!")

def remove_cached_files():
    confirm_working_directory()
    print_header("Remover pasta/arquivo do GitHub (Manter no PC)")

    print("O que você deseja remover do rastreamento do Git ?")
    print("[1] node_modules (React Native / Node)")
    print("[2] venv (Python)")
    print("[3] Outro arquivo/pasta personalizado")
    opcao = input("➔  ").strip()

    if opcao == '2':
        target = "venv"
    elif opcao == '3':
        target = input("Digite o nome exato da pasta ou arquivo: ").strip()
    elif opcao == 'x':
        return False
    else:
        target = "node_modules"

    if not target:
        target = "node_modules"

    print(f"\n➔ Removendo '{target}' do rastreamento do Git...")
    if run_command(f"git rm -r --cached {target}"):
        create_gitignore_if_missing()
        commit_msg = f"fix: remove {target} do rastreamento do remoto"
        run_command(f'git commit -m "{commit_msg}"')
        if run_command("git push"):
            print(f"\n✅ SUCESSO: '{target}' foi removido do GitHub e mantido no PC!")
        else:
            print(f"\n⚠️ O push falhou. Execute 'git push' manualmente.")
    else:
        print(f"\n⚠️ Não foi possível remover '{target}'.")

def create_github_repo_online(name_repositoring, github_user, is_private=False):
    if check_gh_installed() and check_gh_authenticated():
        visibility = "--private" if is_private else "--public"
        cmd = f"gh repo create {name_repositoring} {visibility} --source=. --remote=origin"
        if run_command(cmd):
            print(f"✅ Repositório '{name_repositoring}' criado no GitHub com sucesso!")
            return True

    print("\n" + "="*60)
    print("📌 CRIE O REPOSITÓRIO VAZIO NO SITE DO GITHUB (SEM README/.gitignore)")
    print("="*60)
    input("Pressione ENTER assim que tiver criado o repositório...")
    return False

def show_git_utilities():
    while True:
        print_header("Menu de Utilitários e Verificação Git")
        print("[1] Ver Status atual (git status)")
        print("[2] Ver Histórico resumido (git log --oneline)")
        print("[3] Ver Histórico completo (git log)")
        print("[4] Ver Histórico detalhado (git reflog)")
        print("[5] Ver Branches locais (git branch)")
        print("[6] Ver Remotos configurados (git remote -v)")
        print("[7] Criar/Alternar para nova Branch")
        print("[8] Desfazer/Resetar alterações (git reset)")
        print("[9] Apagar pasta do GitHub sem apagar do PC")
        print("[10] Excluir commits remotos")
        print("[V] Voltar ao menu principal")

        escolha = input("➔  ").strip()

        if escolha == '1':
            run_command("git status", time_seep=2)
        elif escolha == '2':
            run_command("git --no-pager log --oneline -n 10", time_seep=2)
        elif escolha == '3':
            run_command("git --no-pager log -n 5", time_seep=2)
        elif escolha == '4':
            run_command("git --no-pager reflog -n 10", time_seep=2)
        elif escolha == '5':
            run_command("git branch", time_seep=2)
        elif escolha == '6':
            run_command("git remote -v", time_seep=2)
        elif escolha == '7':
            branch_name = input("Digite o nome da branch: ").strip()
            if branch_name:
                run_command(f"git checkout -b {branch_name}")
        elif escolha == '8':
            print("[a] Reset leve (git reset --soft HEAD~1)")
            print("[b] Reset HARD (git reset --hard HEAD)")
            sub = input("➔  ").strip().lower()
            if sub == 'a':
                run_command("git reset --soft HEAD~1")
            elif sub == 'b':
                if input("Tem certeza? (s/N): ").strip().lower() == 's':
                    run_command("git reset --hard HEAD")
        elif escolha == '9':
            remove_cached_files()
        elif escolha == '10':
            if input("Tem certeza que deseja zerar o histórico remoto? (s/N): ").strip().lower() == 's':
                run_command("git checkout --orphan temp_branch")
                run_command("git add .")
                run_command('git commit -m "Histórico zerado"')
                run_command("git branch -M main")
                run_command("git push origin main --force")
        elif escolha == 'v':
            return True
        elif escolha == 'x':
            return False

def get_name_user():
    while True:
        print_header("Assistente Automatizado de Git & GitHub")
        github_user = run_command("git config --global user.name", show_output=False, capture=True, verbose=False)
        print(f"Usuário atual ➔ {github_user or 'Não configurado'}")
        opcao = input("O nome está correto? (S/n): ").strip().lower()
        if opcao == 'n':
            github_user = input("Qual o nome do usuário do GitHub? ").strip()
        elif opcao == 'x':
            return False
        if github_user:
            return github_user

def configure_git_global(username):
    print_header("Configuração Global do Git")
    current_user = run_command("git config --global user.name", show_output=False, capture=True, verbose=False)
    current_email = run_command("git config --global user.email", show_output=False, capture=True, verbose=False)

    if not current_user or not current_email:
        email = input(f"Informe seu e-mail do GitHub ({username}@gmail.com): ").strip()
        run_command(f'git config --global user.name "{username}"')
        run_command(f'git config --global user.email "{email}"')
        run_command('git config --global init.defaultBranch main')
    return True

def confirm_working_directory():
    while True:
        print_header("Pasta de Trabalho")
        current_dir = os.getcwd()
        print(f"Pasta atual ➔ {current_dir}")
        opcao = input("Confirmar pasta? [S/n]: ").strip().lower()
        if opcao == 'x':
            return None
        if opcao not in ['n', 'nao', 'não']:
            break
        novo = input("Digite o caminho completo da pasta: ").strip().strip('"')
        if os.path.exists(novo) and os.path.isdir(novo):
            os.chdir(novo)
            break
        print("❌ Caminho inválido!")
    return True

def get_name_repositoring(github_user):
    name_repositoring = Path(os.getcwd()).name
    print_header("Nome do repositório")
    print(f"Repositório sugerido ➔ {name_repositoring}")
    if input("Confirmar? (S/n): ").strip().lower() in ['n', 'nao', 'não']:
        name_repositoring = input("Digite o nome correto: ").strip()
    return name_repositoring

def update_from_github():
    if not confirm_working_directory():
        return False
    print_header("Atualizar arquivos do GitHub")
    if not Path(".git").exists():
        print("❌ Pasta sem repositório Git.")
        input("ENTER para continuar...")
        return False

    branch = run_command("git branch --show-current", show_output=False, capture=True, verbose=False)
    run_command("git fetch origin")

    print("\n[1] Atualizar preservando alterações (Stash)")
    print("[2] Fazer commit local antes de atualizar")
    print("[3] Substituir tudo pela versão do GitHub")
    print("[4] Cancelar")
    opcao = input("Escolha (1-4): ").strip()

    if opcao == '1':
        run_command('git stash push --include-untracked -m "Backup automático"')
        run_command(f"git pull --ff-only origin {branch}")
        run_command("git stash pop")
    elif opcao == '2':
        run_command("git add -A")
        run_command(f'git commit -m "Backup local - {datetime.now()}"')
        run_command(f"git pull --ff-only origin {branch}")
    elif opcao == '3':
        if input("Digite SUBSTITUIR para confirmar: ").strip() == "SUBSTITUIR":
            run_command(f"git reset --hard origin/{branch}")
            run_command("git clean -fd")

    input("ENTER para continuar...")
    return True

def main():
    check_git_installed()
    github_user = get_name_user()
    if not github_user or not configure_git_global(github_user):
        return

    while True:
        print_header(f"Menu Principal - {github_user}")
        print("[S] Repositório já existe")
        print("[N] Criar repositório novo")
        print("[U] Utilitários")
        print("[X] Sair")
        escolha = input("➔ ").strip().lower()

        if escolha == 'x':
            break
        elif escolha in ['s', 'sim']:
            name_repositoring = get_name_repositoring(github_user)
            if not name_repositoring:
                continue
            repo_url = f"https://github.com/{github_user}/{name_repositoring}.git"

            print_header(f"Repositório: {name_repositoring}")
            print("[C] Clonar")
            print("[P] 🚀 ENVIAR Seguro (Detecta branch atual, pull preventivo e push)")
            print("[E] ⚠️  ENVIAR Forçado (--force com aviso crítico)")
            print("[A] Atualizar do GitHub")
            print("[U] Utilitários")
            print("[V] Voltar")
            acao = input("➔ ").strip().lower()

            if acao == 'c':
                confirm_working_directory()
                run_command(f"git clone {repo_url}")
            elif acao == 'p':
                confirm_working_directory()

                # MELHORIA: Detecta branch atual automaticamente
                current_branch = run_command("git branch --show-current", show_output=False, capture=True, verbose=False) or "main"
                print(f"🌿 Branch ativa detectada: {current_branch}")

                print("\n1. Verificando alterações (git status)...")
                run_command("git status")

                print("\n2. Adicionando arquivos (git add .)...")
                if not run_command("git add ."):
                    input("❌ Erro ao adicionar arquivos. ENTER...")
                    continue

                msg = input("\n3. Mensagem do commit: ").strip()
                if not msg:
                    msg = f"update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

                if not run_command(f'git commit -m "{msg}"'):
                    print("⚠️ Nenhuma alteração nova para commitar.")
                    input("ENTER...")
                    continue

                print(f"\n4. Sincronizando com o remoto antes de enviar (git pull --rebase origin {current_branch})...")
                run_command(f"git pull --rebase origin {current_branch}")

                print(f"\n5. Enviando com segurança (git push origin {current_branch})...")
                if run_command(f"git push origin {current_branch}"):
                    print("\n✅ Sucesso! Alterações enviadas com segurança sem afetar a Vercel.")
                else:
                    print("\n⚠️ Falha no push. Verifique conflitos.")

                input("\nPressione ENTER para continuar...")

            elif acao == 'e':
                confirm_working_directory()
                print_header("⚠️ AVISO CRÍTICO: --FORCE")
                print("Sobrescreverá o histórico remoto. Risco de afetar a Vercel.")
                if input("Digite 'SIM' para confirmar: ").strip() != "SIM":
                    continue

                if Path(".git").exists():
                    shutil.rmtree(".git", ignore_errors=True)

                run_command("git init")
                run_command("git branch -M main")
                run_command("git add .")
                run_command(f'git commit -m "{github_user} {datetime.now()} force-update"')

                remotes = run_command("git remote -v", show_output=False, capture=True, verbose=False)
                if "origin" in remotes:
                    run_command(f"git remote set-url origin {repo_url}")
                else:
                    run_command(f"git remote add origin {repo_url}")

                run_command("git push origin main --force")
                input("ENTER...")

            elif acao == 'a':
                update_from_github()
            elif acao == 'u':
                show_git_utilities()

        elif escolha == 'n':
            confirm_working_directory()
            name_repositoring = get_name_repositoring(github_user)
            repo_url = f"https://github.com/{github_user}/{name_repositoring}.git"

            cli_created = create_github_repo_online(name_repositoring, github_user)
            create_gitignore_if_missing()

            if not Path(".git").exists():
                run_command("git init")
            run_command("git add .")
            run_command(f'git commit -m "{github_user} Initial"')
            run_command("git branch -M main")

            if not cli_created:
                remotes = run_command("git remote -v", show_output=False, capture=True, verbose=False)
                if "origin" in remotes:
                    run_command(f"git remote set-url origin {repo_url}")
                else:
                    run_command(f"git remote add origin {repo_url}")

            run_command("git push -u origin main")
            input("ENTER...")

        elif escolha == 'u':
            show_git_utilities()

if __name__ == "__main__":
    main()
