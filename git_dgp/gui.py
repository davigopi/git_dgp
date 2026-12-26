# -*- coding: utf-8 -*-
"""
===============================================================================
  GIT AUTO HELPER - PYSIDE6 GUI (Assistente Interativo de Git e GitHub)
===============================================================================
  Interface gráfica completa em PySide6 replicando e expandindo todas as
  funcionalidades do script original git_dgp.py.
===============================================================================
"""

import sys
import os
import subprocess
from datetime import datetime
from pathlib import Path

# Fix Windows DLL load issues for PySide6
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

from PySide6.QtCore import Qt, QThread, Signal, Slot

# Garantir GitHub CLI no PATH no Windows
if sys.platform == "win32":
    gh_cli_dir = Path(r"C:\Program Files\GitHub CLI")
    if gh_cli_dir.exists():
        gh_path_str = str(gh_cli_dir)
        current_path = os.environ.get("PATH", "")
        if gh_path_str not in current_path:
            os.environ["PATH"] = gh_path_str + os.pathsep + current_path
from PySide6.QtGui import QFont, QIcon, QTextCursor, QColor
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QPushButton, QLabel, QLineEdit, QTextEdit, QComboBox,
    QCheckBox, QMessageBox, QFileDialog, QInputDialog, QGroupBox,
    QGridLayout, QSplitter, QListWidget, QListWidgetItem
)


class GitWorker(QThread):
    """Worker thread para executar comandos Git/GitHub sem travar a interface gráfica."""
    output_signal = Signal(str, bool)  # (texto, is_error)
    finished_signal = Signal(bool, str)  # (sucesso, output_final)

    def __init__(self, command, cwd=None):
        super().__init__()
        self.command = command
        self.cwd = cwd

    def run(self):
        try:
            self.output_signal.emit(f"➔ Executando: {self.command}\n", False)
            process = subprocess.Popen(
                self.command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=self.cwd,
                encoding='utf-8',
                errors='replace'
            )
            stdout, stderr = process.communicate()
            
            if stdout:
                self.output_signal.emit(stdout, False)
            if stderr:
                is_err = process.returncode != 0
                self.output_signal.emit(stderr, is_err)

            success = (process.returncode == 0)
            self.finished_signal.emit(success, stdout + stderr)
        except Exception as e:
            self.output_signal.emit(f"[EXCEÇÃO] {str(e)}\n", True)
            self.finished_signal.emit(False, str(e))


class GitDgpWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Git dgp")
        
        # Carregar ícone da aplicação
        if sys.platform == "win32":
            try:
                import ctypes
                ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("dgp.git.helper.1.0")
            except Exception:
                pass

        icon_path = Path("git_dgp.ico")
        if getattr(sys, "frozen", False):
            icon_path = Path(sys._MEIPASS) / "git_dgp.ico"
        if not icon_path.exists():
            icon_path = Path(__file__).resolve().parent.parent / "git_dgp.ico"
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.resize(1000, 750)
        self.current_dir = os.getcwd()
        self.github_user = self.get_git_config("user.name") or ""
        self.github_email = self.get_git_config("user.email") or ""

        self.init_ui()
        self.check_environment()

    def get_git_config(self, key):
        try:
            res = subprocess.run(
                f"git config --global {key}",
                shell=True,
                capture_output=True,
                text=True,
                check=True,
                cwd=self.current_dir
            )
            return res.stdout.strip()
        except:
            return ""

    def init_ui(self):
        # Estilo visual moderno (Dark/Clean Theme)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e2e;
                color: #cdd6f4;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QWidget {
                background-color: #1e1e2e;
                color: #cdd6f4;
                font-size: 13px;
            }
            QGroupBox {
                border: 1px solid #313244;
                border-radius: 8px;
                margin-top: 10px;
                font-weight: bold;
                color: #89b4fa;
                background-color: #181825;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
            }
            QPushButton {
                background-color: #313244;
                color: #cdd6f4;
                border: none;
                border-radius: 6px;
                padding: 6px 10px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45475a;
            }
            QPushButton:pressed {
                background-color: #585b70;
            }
            QPushButton#btn_primary {
                background-color: #89b4fa;
                color: #11111b;
            }
            QPushButton#btn_primary:hover {
                background-color: #b4befe;
            }
            QPushButton#btn_danger {
                background-color: #f38ba8;
                color: #11111b;
            }
            QPushButton#btn_danger:hover {
                background-color: #eba0ac;
            }
            QLineEdit, QComboBox, QTextEdit {
                background-color: #11111b;
                color: #cdd6f4;
                border: 1px solid #313244;
                border-radius: 6px;
                padding: 6px;
            }
            QLineEdit:focus, QComboBox:focus, QTextEdit:focus {
                border: 1px solid #89b4fa;
            }
            QTabWidget::pane {
                border: 1px solid #313244;
                border-radius: 8px;
                background-color: #181825;
            }
            QTabBar::tab {
                background-color: #11111b;
                color: #a6adc8;
                padding: 8px 16px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background-color: #313244;
                color: #89b4fa;
                font-weight: bold;
            }
            QLabel {
                background-color: transparent;
            }
        """)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Top Bar: Diretório e Status
        top_layout = QHBoxLayout()
        self.lbl_dir = QLabel(f"📂 Pasta Atual: {self.current_dir}")
        self.lbl_dir.setStyleSheet("font-weight: bold; color: #a6e3a1;")
        btn_change_dir = QPushButton("Alterar Pasta")
        btn_change_dir.clicked.connect(self.change_directory)

        top_layout.addWidget(self.lbl_dir, 1)
        top_layout.addWidget(btn_change_dir)
        main_layout.addLayout(top_layout)

        # Splitter entre Abas e Terminal Console
        splitter = QSplitter(Qt.Vertical)
        main_layout.addWidget(splitter)

        # Widget de Abas
        tabs_widget = QTabWidget()
        splitter.addWidget(tabs_widget)

        # Aba 1: Operações Git (Unificada)
        tab_ops = QWidget()
        ops_layout = QVBoxLayout(tab_ops)
        
        # Grupo 1: Configuração do Repositório
        grp_repo = QGroupBox("📌 Repositório Alvo")
        repo_grid = QGridLayout(grp_repo)

        repo_grid.addWidget(QLabel("Nome do Repositório / URL:"), 0, 0)
        self.txt_repo_name = QLineEdit(Path(self.current_dir).name)
        self.txt_repo_name.setPlaceholderText("ex: meu-projeto ou URL completa")
        repo_grid.addWidget(self.txt_repo_name, 0, 1)

        self.chk_private = QCheckBox("Repositório Privado")
        repo_grid.addWidget(self.chk_private, 0, 2)
        ops_layout.addWidget(grp_repo)

        # Grupo 2: Ações Principais
        grp_actions = QGroupBox("⚡ Operações Principais")
        act_grid = QGridLayout(grp_actions)

        btn_create_repo = QPushButton("✨ Criar no GitHub\n(gh repo create / push)")
        btn_create_repo.setObjectName("btn_primary")
        btn_create_repo.clicked.connect(self.action_create_new_repo)
        act_grid.addWidget(btn_create_repo, 0, 0)

        btn_safe_push = QPushButton("🚀 Enviar Seguro\n(git add && push)")
        btn_safe_push.setObjectName("btn_primary")
        btn_safe_push.clicked.connect(self.action_safe_push)
        act_grid.addWidget(btn_safe_push, 0, 1)

        btn_force_push = QPushButton("⚠️ Enviar Forçado\n(git push --force)")
        btn_force_push.setObjectName("btn_danger")
        btn_force_push.clicked.connect(self.action_force_push)
        act_grid.addWidget(btn_force_push, 0, 2)

        btn_update_git = QPushButton("⬇️ Receber do GitHub\n(git pull / stash)")
        btn_update_git.clicked.connect(self.action_update_github)
        act_grid.addWidget(btn_update_git, 1, 0)

        btn_clone = QPushButton("📥 Clonar Repositório\n(git clone)")
        btn_clone.clicked.connect(self.action_clone)
        act_grid.addWidget(btn_clone, 1, 1)

        btn_new_branch = QPushButton("➕ Criar / Mudar Branch\n(git checkout -b)")
        btn_new_branch.clicked.connect(self.action_new_branch)
        act_grid.addWidget(btn_new_branch, 1, 2)

        btn_install_gh = QPushButton("🛠️ Instalar GitHub CLI\n(Automático / Admin)")
        btn_install_gh.clicked.connect(self.auto_install_gh_cli)
        act_grid.addWidget(btn_install_gh, 2, 0)

        btn_gh_login = QPushButton("🔐 Login GitHub\n(gh auth login)")
        btn_gh_login.clicked.connect(self.auto_gh_login)
        act_grid.addWidget(btn_gh_login, 2, 1)

        btn_rename_repo = QPushButton("✏️ Renomear Repositório\n(gh repo rename)")
        btn_rename_repo.clicked.connect(self.action_rename_repo)
        act_grid.addWidget(btn_rename_repo, 2, 2)

        ops_layout.addWidget(grp_actions)

        # Grupo 3: Ferramentas & Consultas Git
        grp_utils = QGroupBox("🔍 Ferramentas & Consultas Git")
        utils_grid = QGridLayout(grp_utils)

        btn_status = QPushButton("📊 Status Atual\n(git status)")
        btn_status.clicked.connect(lambda: self.run_git_cmd("git status"))
        utils_grid.addWidget(btn_status, 0, 0)

        btn_branch = QPushButton("🌿 Listar Branches\n(git branch)")
        btn_branch.clicked.connect(lambda: self.run_git_cmd("git branch"))
        utils_grid.addWidget(btn_branch, 0, 1)

        btn_remote = QPushButton("🌐 Repos Remotos\n(git remote -v)")
        btn_remote.clicked.connect(lambda: self.run_git_cmd("git remote -v"))
        utils_grid.addWidget(btn_remote, 0, 2)

        btn_log_line = QPushButton("📜 Hist. Resumido\n(git log --oneline)")
        btn_log_line.clicked.connect(lambda: self.run_git_cmd("git --no-pager log --oneline -n 10"))
        utils_grid.addWidget(btn_log_line, 1, 0)

        btn_log_full = QPushButton("📖 Hist. Completo\n(git log)")
        btn_log_full.clicked.connect(lambda: self.run_git_cmd("git --no-pager log -n 5"))
        utils_grid.addWidget(btn_log_full, 1, 1)

        btn_reflog = QPushButton("🔍 Hist. Reflog\n(git reflog)")
        btn_reflog.clicked.connect(lambda: self.run_git_cmd("git --no-pager reflog -n 10"))
        utils_grid.addWidget(btn_reflog, 1, 2)

        btn_cached = QPushButton("🗑️ Remover Cache\n(git rm --cached)")
        btn_cached.clicked.connect(self.action_remove_cached)
        utils_grid.addWidget(btn_cached, 2, 0)

        btn_reset = QPushButton("⏪ Desfazer / Reset\n(git reset)")
        btn_reset.setObjectName("btn_danger")
        btn_reset.clicked.connect(self.action_reset_menu)
        utils_grid.addWidget(btn_reset, 2, 1)

        btn_clear_history = QPushButton("⚠️ Zerar Histórico\n(git checkout --orphan)")
        btn_clear_history.setObjectName("btn_danger")
        btn_clear_history.clicked.connect(self.action_clear_remote_history)
        utils_grid.addWidget(btn_clear_history, 2, 2)

        ops_layout.addWidget(grp_utils)
        ops_layout.addStretch()
        tabs_widget.addTab(tab_ops, "🚀 Operações Git")

        # Aba 3: Configurações
        tab_config = QWidget()
        config_layout = QVBoxLayout(tab_config)

        grp_config = QGroupBox("Configurações Globais do Git")
        cfg_grid = QGridLayout(grp_config)

        cfg_grid.addWidget(QLabel("Usuário Git (user.name):"), 0, 0)
        self.txt_git_user = QLineEdit(self.github_user)
        cfg_grid.addWidget(self.txt_git_user, 0, 1)

        cfg_grid.addWidget(QLabel("E-mail Git (user.email):"), 1, 0)
        self.txt_git_email = QLineEdit(self.github_email)
        cfg_grid.addWidget(self.txt_git_email, 1, 1)

        btn_save_config = QPushButton("Salvar Configurações Globais")
        btn_save_config.setObjectName("btn_primary")
        btn_save_config.clicked.connect(self.save_git_config)
        cfg_grid.addWidget(btn_save_config, 2, 0, 1, 2)

        config_layout.addWidget(grp_config)
        config_layout.addStretch()
        tabs_widget.addTab(tab_config, "⚙️ Configurações")

        # Aba 4: Gerenciamento de Arquivos e .gitignore
        tab_files = QWidget()
        files_layout = QVBoxLayout(tab_files)

        grp_files = QGroupBox("📁 Seleção de Arquivos e Pastas para o .gitignore")
        files_grid = QVBoxLayout(grp_files)

        self.lbl_gitignore_path = QLabel(f"📄 Caminho do .gitignore ativo: {Path(self.current_dir) / '.gitignore'}")
        self.lbl_gitignore_path.setStyleSheet("font-weight: bold; color: #89b4fa;")
        files_grid.addWidget(self.lbl_gitignore_path)

        files_grid.addWidget(QLabel("Marque os arquivos/pastas que **NÃO** serão enviados ao Git (adicionar ao .gitignore):"))

        self.file_list_widget = QListWidget()
        files_grid.addWidget(self.file_list_widget)

        btn_layout_files = QGridLayout()
        
        btn_refresh_files = QPushButton("🔄 Atualizar Lista")
        btn_refresh_files.setObjectName("btn_primary")
        btn_refresh_files.clicked.connect(self.load_project_files)
        
        btn_prohibited = QPushButton("🚨 Arquivos Proibidos")
        btn_prohibited.setObjectName("btn_primary")
        btn_prohibited.clicked.connect(self.toggle_prohibited_files)
        
        btn_clean_heavy = QPushButton("🧹 Limpar Cache / >100MB")
        btn_clean_heavy.setObjectName("btn_primary")
        btn_clean_heavy.clicked.connect(self.action_clean_heavy_files)
        
        btn_verify_heavy = QPushButton("🔍 Verificar Pronto para Envio")
        btn_verify_heavy.setObjectName("btn_primary")
        btn_verify_heavy.clicked.connect(self.action_verify_large_files)

        btn_update_gitignore_sel = QPushButton("📄 Atualizar .gitignore com Marcados")
        btn_update_gitignore_sel.setObjectName("btn_primary")
        btn_update_gitignore_sel.clicked.connect(self.save_gitignore_from_selection)
        
        # 1ª linha
        btn_layout_files.addWidget(btn_refresh_files, 0, 0)
        btn_layout_files.addWidget(btn_prohibited, 0, 1)
        btn_layout_files.addWidget(btn_clean_heavy, 0, 2)
        
        # 2ª linha
        btn_layout_files.addWidget(btn_verify_heavy, 1, 0)
        btn_layout_files.addWidget(btn_update_gitignore_sel, 1, 1)
        
        files_grid.addLayout(btn_layout_files)

        files_layout.addWidget(grp_files)
        tabs_widget.addTab(tab_files, "📁 Arquivos & .gitignore")

        # Carregar arquivos iniciais
        self.load_project_files()

        # Console / Terminal de Saída (Inferior)
        console_widget = QWidget()
        console_layout = QVBoxLayout(console_widget)
        console_layout.setContentsMargins(0, 0, 0, 0)
        
        console_header = QHBoxLayout()
        console_header.addWidget(QLabel("💻 Console / Logs de Execução:"))
        btn_clear_console = QPushButton("Limpar Console")
        btn_clear_console.clicked.connect(lambda: self.txt_console.clear())
        console_header.addWidget(btn_clear_console, 0, Qt.AlignRight)
        console_layout.addLayout(console_header)

        self.txt_console = QTextEdit()
        self.txt_console.setReadOnly(True)
        self.txt_console.setFont(QFont("Consolas", 10))
        console_layout.addWidget(self.txt_console)

        splitter.addWidget(console_widget)
        splitter.setSizes([450, 250])

    def log_output(self, text, is_error=False):
        cursor = self.txt_console.textCursor()
        cursor.movePosition(QTextCursor.End)
        
        # Colorir erros em vermelho
        format_text = self.txt_console.currentCharFormat()
        if is_error:
            format_text.setForeground(QColor("#f38ba8"))
        else:
            format_text.setForeground(QColor("#cdd6f4"))
        
        cursor.setCharFormat(format_text)
        cursor.insertText(text)
        self.txt_console.setTextCursor(cursor)
        self.txt_console.ensureCursorVisible()

    def run_git_cmd(self, command, custom_cwd=None):
        cwd = custom_cwd or self.current_dir
        self.worker = GitWorker(command, cwd)
        self.worker.output_signal.connect(self.log_output)
        self.worker.finished_signal.connect(self.on_git_finished)
        self.worker.start()

    @Slot(bool, str)
    def on_git_finished(self, success, output):
        if success:
            QMessageBox.information(self, "Sucesso", "✅ Operação Git concluída com sucesso!")
            self.log_output("\n✅ SUCESSO: Operação concluída!\n", False)
        else:
            QMessageBox.warning(self, "Aviso / Erro", "⚠️ A operação Git falhou ou retornou erros. Verifique o console acima.")
            self.log_output("\n❌ FALHA: A operação encontrou erros.\n", True)

    def check_environment(self):
        # Verifica se Git está instalado
        try:
            subprocess.run("git --version", shell=True, check=True, capture_output=True)
        except:
            QMessageBox.critical(self, "Erro Crítico", "O Git não está instalado ou não está no PATH do sistema!")
            
        # Verifica GitHub CLI (gh)
        gh_installed = False
        try:
            res = subprocess.run("gh --version", shell=True, capture_output=True, text=True)
            gh_installed = (res.returncode == 0)
        except:
            pass
        
        gh_status = "✅ Disponível" if gh_installed else "⚠️ Não instalado/autenticado"
        status_msg = f"📂 Pasta: {self.current_dir} | Git User: {self.github_user or 'Não configurado'} | GitHub CLI (gh): {gh_status}"
        self.log_output(f"{status_msg}\n", False)

    def auto_install_gh_cli(self):
        self.log_output("🚀 Iniciando instalação automática do GitHub CLI via PowerShell (Admin)...\n", False)
        script = (
            "Start-Process powershell -Verb RunAs -ArgumentList "
            "'-NoExit', '-Command', "
            "\"Write-Host '=== Instalando GitHub CLI ==='; "
            "winget install GitHub.cli --accept-source-agreements --accept-package-agreements; "
            "$ghPath = 'C:\\Program Files\\GitHub CLI'; "
            "if (Test-Path \"$ghPath\\gh.exe\") { "
            "  Write-Host 'GitHub CLI encontrado!'; "
            "  [Environment]::SetEnvironmentVariable('Path', $env:Path + \";$ghPath\", [EnvironmentVariableTarget]::Machine); "
            "  $env:Path += \";$ghPath\"; "
            "} else { "
            "  Write-Host 'Verifique a instalação.'; "
            "}; "
            "Write-Host 'Execute agora: gh auth login'; "
            "Read-Host 'Pressione Enter para fechar...'\""
        )
        try:
            subprocess.run(script, shell=True)
            self.log_output("✅ Instalação automática disparada.\n", False)
        except Exception as e:
            self.log_output(f"❌ Erro na instalação automática: {e}\n", True)

    def auto_gh_login(self):
        self.log_output("🔑 Abrindo autenticação do GitHub CLI...\n", False)
        script = (
            "Start-Process powershell -Verb RunAs -ArgumentList "
            "'-NoExit', '-Command', "
            "\"$ghPath = 'C:\\Program Files\\GitHub CLI'; "
            "if (!(Test-Path \"$ghPath\\gh.exe\")) { $ghPath = 'C:\\Program Files (x86)\\GitHub CLI' }; "
            "$env:Path += \";$ghPath\"; "
            "gh auth login; "
            "Read-Host 'Pressione Enter para fechar...'\""
        )
        try:
            subprocess.run(script, shell=True)
        except Exception as e:
            self.log_output(f"❌ Erro ao abrir login: {e}\n", True)

    def change_directory(self):
        dir_path = QFileDialog.getExistingDirectory(self, "Selecionar Pasta de Trabalho", self.current_dir)
        if dir_path:
            self.current_dir = dir_path
            self.lbl_dir.setText(f"📂 Pasta Atual: {self.current_dir}")
            folder_name = Path(self.current_dir).name
            self.txt_repo_name.setText(folder_name)
            self.log_output(f"\n📂 Pasta de trabalho alterada para: {self.current_dir}\n", False)
            if hasattr(self, "file_list_widget"):
                self.load_project_files()

    def save_git_config(self):
        user = self.txt_git_user.text().strip()
        email = self.txt_git_email.text().strip()
        if not user or not email:
            QMessageBox.warning(self, "Aviso", "Preencha o nome e o e-mail do Git.")
            return
        
        try:
            subprocess.run(f'git config --global user.name "{user}"', shell=True, check=True)
            subprocess.run(f'git config --global user.email "{email}"', shell=True, check=True)
            subprocess.run('git config --global init.defaultBranch main', shell=True, check=True)
            self.github_user = user
            self.github_email = email
            QMessageBox.information(self, "Sucesso", "Configurações globais do Git salvas com sucesso!")
            self.log_output("✅ Configurações globais do Git atualizadas.\n", False)
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao salvar configurações: {e}")

    def get_repo_url_or_name(self):
        name = self.txt_repo_name.text().strip()
        if not name:
            name = Path(self.current_dir).name
        
        if "github.com" in name or name.endswith(".git"):
            return name
        
        if not self.github_user:
            self.github_user = self.get_git_config("user.name")
            if not self.github_user:
                self.github_user, _ = QInputDialog.getText(self, "Usuário GitHub", "Informe seu usuário do GitHub:")
        
        if not self.github_user:
            return None
            
        return f"https://github.com/{self.github_user}/{name}.git"

    def action_clone(self):
        url = self.get_repo_url_or_name()
        if not url:
            return
        self.run_git_cmd(f"git clone {url}")

    def auto_protect_large_files(self):
        """Varre o projeto automaticamente antes de add/push em busca de arquivos > 100MB ou pastas proibidas (.next, node_modules),
        atualiza o .gitignore, remove do cache do git e limpa todos os commits locais não enviados (unpushed) que contenham .next."""
        try:
            self.log_output(f"🛡️ [Proteção Automática] Analisando diretório: {self.current_dir}\n", False)
            gitignore_path = Path(self.current_dir) / ".gitignore"
            existing_ignore = set()
            if gitignore_path.exists():
                for line in gitignore_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                    l = line.strip()
                    if l and not l.startswith("#"):
                        existing_ignore.add(l.rstrip("/"))
            
            defaults = [".next", "node_modules", "dist", "build", ".venv", "venv", ".wwebjs_auth", ".wwebjs_cache"]
            updated = False
            for d in defaults:
                if d not in existing_ignore and f"{d}/" not in existing_ignore:
                    existing_ignore.add(f"{d}/")
                    updated = True
            
            # Verificar arquivos soltos > 100MB
            for p in Path(self.current_dir).rglob("*"):
                if p.is_file() and ".git" not in p.parts:
                    try:
                        if p.stat().st_size > 100 * 1024 * 1024:
                            rel = str(p.relative_to(self.current_dir)).replace("\\", "/")
                            if rel not in existing_ignore:
                                existing_ignore.add(rel)
                                updated = True
                    except Exception:
                        pass
            
            if updated or not gitignore_path.exists():
                content = "# Gerenciado automaticamente pelo Git DGP (Anti-Arquivos Grandes)\n" + "\n".join(sorted(existing_ignore)) + "\n"
                gitignore_path.write_text(content, encoding="utf-8")
                self.log_output("🛡️ Proteção automática: .gitignore atualizado para bloquear arquivos > 100MB e itens proibidos.\n", False)

            heavy_targets = [".next", "node_modules", "dist", "build", ".venv", "venv", ".wwebjs_auth", ".wwebjs_cache"]

            # 1. Remover do cache do git
            for target in heavy_targets:
                if (Path(self.current_dir) / target).exists():
                    subprocess.run(f'git rm -r --cached "{target}"', shell=True, cwd=self.current_dir, capture_output=True)

            # 2. Desfazer commits locais pendentes (unpushed) se continham .next ou arquivos pesados
            try:
                res = subprocess.run("git branch --show-current", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                branch = res.stdout.strip() or "main"
                
                remote_check = subprocess.run(f"git rev-parse --verify origin/{branch}", shell=True, capture_output=True, cwd=self.current_dir)
                if remote_check.returncode == 0:
                    log_unpushed = subprocess.run(f"git log origin/{branch}..HEAD --name-only --format=", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                    unpushed_files = log_unpushed.stdout if log_unpushed.returncode == 0 else ""
                    if any(t in unpushed_files for t in heavy_targets) or any(line.strip().startswith(".next") for line in unpushed_files.splitlines()):
                        self.log_output("🔄 Removendo arquivos proibidos/pesados de todos os commits locais não enviados (soft reset)...\n", False)
                        res_reset = subprocess.run(f"git reset --soft origin/{branch}", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                        if res_reset.returncode != 0:
                            self.log_output(f"❌ Falha no git reset: {res_reset.stderr}\n", True)
                else:
                    head_files = subprocess.run("git ls-tree -r HEAD --name-only", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                    if head_files.returncode == 0 and (any(t in head_files.stdout for t in heavy_targets) or any(line.strip().startswith(".next") for line in head_files.stdout.splitlines())):
                        self.log_output("🔄 Removendo arquivos proibidos do commit local inicial...\n", False)
                        res_reset = subprocess.run("git reset --soft HEAD~1", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                        if res_reset.returncode != 0:
                            self.log_output(f"❌ Falha no git reset HEAD~1: {res_reset.stderr}\n", True)

                for target in heavy_targets:
                    res_rm = subprocess.run(f'git rm -r --cached "{target}"', shell=True, capture_output=True, text=True, cwd=self.current_dir)
                    if res_rm.returncode == 0:
                        self.log_output(f"✅ Removido do cache: {target}\n", False)
            except Exception as e:
                self.log_output(f"❌ Exceção na proteção automática: {str(e)}\n", True)

        except Exception as e:
            self.log_output(f"❌ Exceção geral na proteção automática: {str(e)}\n", True)

        except Exception as e:
            pass

    def action_clean_heavy_files(self):
        project_path = Path(self.current_dir)
        reply = QMessageBox.question(
            self, "Limpar Arquivos Pesados e Cache",
            f"Deseja escanear o projeto, atualizar o .gitignore, remover arquivos > 100MB / .next do cache do Git e limpar commits pendentes?\n\n📂 Pasta alvo: {project_path}",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.Yes
        )
        if reply == QMessageBox.Yes:
            self.auto_protect_large_files()
            QMessageBox.information(self, "Sucesso", f"✅ Limpeza de arquivos pesados concluída na pasta:\n{project_path}")
            self.load_project_files()

    def action_verify_large_files(self):
        project_path = Path(self.current_dir)
        report = []
        report.append(f"📁 Diretório analisado: {project_path}\n")
        
        has_errors = False

        # 1. Verificar se é repositório Git
        git_dir = project_path / ".git"
        if not git_dir.exists():
            report.append("❌ ERRO: O diretório não é um repositório Git (.git não encontrado).")
            report.append("   (Dica: Use 'Criar no GitHub' para inicializar e publicar o projeto).\n")
            has_errors = True
        else:
            report.append("✅ Repositório Git inicializado.")

        # 2. Verificar Remote (GitHub)
        remote_url = ""
        try:
            res = subprocess.run("git remote -v", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            if res.returncode == 0 and res.stdout.strip():
                remote_url = res.stdout.strip()
                report.append(f"✅ Repositório Remoto configurado:\n{remote_url}")
            else:
                report.append("⚠️ AVISO: Nenhum repositório remoto (origin) configurado.")
                report.append("   (Dica: O projeto ainda não está ligado ao GitHub).\n")
                has_errors = True
        except Exception:
            report.append("⚠️ Não foi possível verificar o remote do Git.")

        # 3. Verificar Branch Atual
        branch = "main"
        try:
            res = subprocess.run("git branch --show-current", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            branch = res.stdout.strip() or "main"
            report.append(f"🌿 Branch atual: {branch}")
        except Exception:
            pass

        # 4. Verificar arquivos pesados (> 100MB) ou proibidos rastreados OU em commits não enviados
        tracked_heavy = []
        try:
            res = subprocess.run("git ls-files", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            if res.returncode == 0:
                for line in res.stdout.splitlines():
                    file_path = project_path / line.strip()
                    if ".next" in line or line.startswith("node_modules/"):
                        tracked_heavy.append(f"  - {line} (Pasta proibida rastreada!)")
                    elif file_path.exists():
                        try:
                            if file_path.stat().st_size > 100 * 1024 * 1024:
                                tracked_heavy.append(f"  - {line} (>100MB & Rastreado pelo Git!)")
                        except:
                            pass

            check_remote = subprocess.run(f"git rev-parse --verify origin/{branch}", shell=True, capture_output=True, cwd=self.current_dir)
            if check_remote.returncode == 0:
                log_unpushed = subprocess.run(f"git log origin/{branch}..HEAD --name-only --format=", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                if log_unpushed.returncode == 0:
                    for line in log_unpushed.stdout.splitlines():
                        line = line.strip()
                        if line and (".next" in line or line.startswith("node_modules/")):
                            item_str = f"  - {line} (Em commit não enviado!)"
                            if item_str not in tracked_heavy:
                                tracked_heavy.append(item_str)
        except Exception:
            pass
        except Exception:
            pass

        if tracked_heavy:
            report.append("\n❌ BLOQUEIO NO GITHUB: Os seguintes arquivos pesados/proibidos estão SENDO RASTREADOS:")
            report.extend(tracked_heavy)
            report.append("   ➡️ O GitHub rejeita envios com arquivos > 100MB ou pastas como .next e node_modules.")
            report.append("   (Dica: Clique no botão '🧹 Limpar Cache / >100MB' para removê-los do rastreamento).\n")
            has_errors = True
        else:
            report.append("✅ Nenhum arquivo proibido ou > 100MB está sendo rastreado pelo Git.")

        # 5. Verificar Status / Alterações não commitadas
        try:
            status_res = subprocess.run("git status --porcelain", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            if status_res.returncode == 0 and status_res.stdout.strip():
                uncommitted_count = len(status_res.stdout.splitlines())
                report.append(f"⚠️ Existem {uncommitted_count} alteração(ões) não commitadas no working tree.")
                report.append("   (Dica: Clique em 'Enviar Seguro' para comitar e enviar automaticamente).")
            else:
                report.append("✅ Working tree limpo (sem alterações pendentes de commit).")
        except Exception:
            pass

        # 6. Verificar commits não enviados (Unpushed commits)
        try:
            check_remote = subprocess.run(f"git rev-parse --verify origin/{branch}", shell=True, capture_output=True, cwd=self.current_dir)
            if check_remote.returncode == 0:
                unpushed = subprocess.run(f"git log origin/{branch}..HEAD --oneline", shell=True, capture_output=True, text=True, cwd=self.current_dir)
                if unpushed.returncode == 0 and unpushed.stdout.strip():
                    count_unpushed = len(unpushed.stdout.splitlines())
                    report.append(f"📤 Existem {count_unpushed} commit(s) local(is) aguardando 'git push'.")
                else:
                    report.append("✅ O repositório local está sincronizado com o GitHub (sem commits pendentes para push).")
            else:
                report.append("ℹ️ A branch remota ainda não existe (será criada no primeiro push).")
        except Exception:
            pass

        if not has_errors and not tracked_heavy:
            report.append("\n🎉 TUDO CERTO PARA ENVIAR! O projeto está pronto para ser enviado ao GitHub com 'Enviar Seguro'.")
        else:
            report.append("\n⚠️ ATENÇÃO: Resolva os itens acima para conseguir enviar com sucesso ao GitHub.")

        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Diagnóstico de Envio para o GitHub")
        msg_box.setText("\n".join(report))
        msg_box.setIcon(QMessageBox.Icon.Information if not has_errors and not tracked_heavy else QMessageBox.Icon.Warning)
        msg_box.exec()
        
        self.log_output("\n".join(report) + "\n\n", has_errors)

    def action_safe_push(self):
        user = self.github_user or self.get_git_config("user.name") or "User"
        default_msg = f"{user} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        # Pergunta mensagem do commit com sugestão automática editável
        msg, ok = QInputDialog.getText(self, "Commit", "Mensagem do commit:", QLineEdit.Normal, default_msg)
        if not ok:
            return
        if not msg:
            msg = default_msg

        # Descobrir branch atual
        try:
            res = subprocess.run("git branch --show-current", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            branch = res.stdout.strip() or "main"
        except:
            branch = "main"

        # Proteção automática contra arquivos grandes e proibidos antes do add
        self.auto_protect_large_files()

        # Adicionar arquivos e verificar se há mudanças para comitar
        subprocess.run("git add .", shell=True, cwd=self.current_dir)
        diff_res = subprocess.run("git diff --cached --quiet", shell=True, cwd=self.current_dir)

        cmds = []
        if diff_res.returncode != 0:
            cmds.append(f'git commit -m "{msg}"')
        
        # Verificar se a branch remota existe antes de dar pull --rebase
        check_remote = subprocess.run(f"git ls-remote --exit-code --heads origin {branch}", shell=True, capture_output=True, cwd=self.current_dir)
        if check_remote.returncode == 0:
            cmds.append(f'git pull --rebase origin {branch}')
        
        cmds.append(f'git push -u origin {branch}')

        cmd = " && ".join(cmds)
        self.run_git_cmd(cmd)

    def action_force_push(self):
        reply = QMessageBox.warning(
            self, "Aviso Crítico --force",
            "Sobrescreverá o histórico remoto com força (--force).\nIsso pode afetar deploys (como Vercel). Deseja continuar?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return

        name = self.txt_repo_name.text().strip() or Path(self.current_dir).name
        url = f"https://github.com/{self.github_user}/{name}.git" if "github.com" not in name else name

        # Remove .git se existir, reinicia e força push
        git_dir = Path(self.current_dir) / ".git"
        if git_dir.exists():
            import shutil
            shutil.rmtree(git_dir, ignore_errors=True)

        user_name = self.github_user or "User"
        cmd = f'git init && git branch -M main && git add . && git commit -m "{user_name} {datetime.now()} force-update"'
        
        # Adicionar remote e push force
        self.run_git_cmd(f'{cmd} && git remote add origin {url} && git push origin main --force')

    def action_update_github(self):
        items = ["Receber preservando alterações (Stash)", "Fazer commit local antes de receber", "Substituir tudo pela versão do GitHub (Hard Reset)"]
        item, ok = QInputDialog.getItem(self, "Receber do GitHub", "Escolha o modo de recebimento:", items, 0, False)
        if not ok:
            return

        try:
            res = subprocess.run("git branch --show-current", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            branch = res.stdout.strip() or "main"
        except:
            branch = "main"

        subprocess.run("git fetch origin", shell=True, cwd=self.current_dir)

        if "Stash" in item:
            cmd = f'git stash push --include-untracked -m "Backup automático" && git pull --ff-only origin {branch} && git stash pop'
            self.run_git_cmd(cmd)
        elif "commit local" in item:
            cmd = f'git add -A && git commit -m "Backup local - {datetime.now()}" && git pull --ff-only origin {branch}'
            self.run_git_cmd(cmd)
        elif "Substituir tudo" in item:
            text, ok_sub = QInputDialog.getText(self, "Confirmação Crítica", "Digite 'SUBSTITUIR' para confirmar a perda de alterações locais:")
            if ok_sub and text == "SUBSTITUIR":
                cmd = f'git reset --hard origin/{branch} && git clean -fd'
                self.run_git_cmd(cmd)

    def action_rename_repo(self):
        current_name = self.txt_repo_name.text().strip() or Path(self.current_dir).name
        new_name, ok = QInputDialog.getText(
            self,
            "Renomear Repositório no GitHub",
            "Digite o novo nome para o repositório no GitHub:",
            QLineEdit.Normal,
            current_name
        )
        if not ok or not new_name.strip():
            return
        
        new_name = new_name.strip()
        if new_name == current_name:
            return

        cmd = f'gh repo rename "{new_name}" --yes'
        self.run_git_cmd(cmd)
        self.txt_repo_name.setText(new_name)

    def action_create_new_repo(self):
        repo_name = self.txt_repo_name.text().strip() or Path(self.current_dir).name
        is_private = self.chk_private.isChecked()
        
        if not self.github_user:
            self.github_user = self.get_git_config("user.name")
            if not self.github_user:
                self.github_user, _ = QInputDialog.getText(self, "Usuário GitHub", "Informe seu usuário do GitHub:")
        
        if not self.github_user:
            return

        # Tentar criar via GitHub CLI (gh)
        cli_created = False
        gh_error_msg = ""
        try:
            visibility = "--private" if is_private else "--public"
            res = subprocess.run(f"gh repo create {repo_name} {visibility} --source=. --remote=origin", shell=True, capture_output=True, text=True, cwd=self.current_dir)
            if res.returncode == 0:
                cli_created = True
                self.log_output(f"✅ Repositório '{repo_name}' criado no GitHub via CLI!\n", False)
            else:
                err_msg = res.stderr.strip() or res.stdout.strip()
                gh_error_msg = err_msg
                if "already exists" in err_msg.lower():
                    cli_created = True
                    self.log_output(f"ℹ️ O repositório '{repo_name}' já existe no GitHub. Usando o repositório existente.\n", False)
                else:
                    self.log_output(f"⚠️ GitHub CLI (gh) não conseguiu criar o repositório: {err_msg}\n", True)
        except Exception as e:
            gh_error_msg = str(e)
            self.log_output(f"⚠️ GitHub CLI (gh) não está instalado ou falhou: {e}\n", True)

        if not cli_created:
            gh_ok = True
            try:
                test_res = subprocess.run("gh --version", shell=True, capture_output=True, text=True)
                if test_res.returncode != 0:
                    gh_ok = False
            except:
                gh_ok = False

            if not gh_ok:
                msg_box = QMessageBox(self)
                msg_box.setIcon(QMessageBox.Icon.Warning)
                msg_box.setWindowTitle("GitHub CLI (gh) Necessário")
                msg_box.setText(
                    "O repositório não pôde ser criado no GitHub porque o GitHub CLI ('gh') não está instalado ou autenticado.\n\n"
                    "Deseja iniciar a instalação automática agora (via winget com privilégios de Administrador)?"
                )
                btn_install_auto = msg_box.addButton("Instalar Automaticamente", QMessageBox.ButtonRole.AcceptRole)
                btn_login_auto = msg_box.addButton("Fazer Login (gh auth login)", QMessageBox.ButtonRole.ActionRole)
                btn_cancel = msg_box.addButton("Cancelar", QMessageBox.ButtonRole.RejectRole)
                msg_box.exec()

                if msg_box.clickedButton() == btn_install_auto:
                    self.auto_install_gh_cli()
                elif msg_box.clickedButton() == btn_login_auto:
                    self.auto_gh_login()
            else:
                QMessageBox.warning(
                    self,
                    "Erro ao criar repositório",
                    f"Não foi possível criar o repositório no GitHub:\n{gh_error_msg}\n\n"
                    "Dica: Se o repositório já existir, verifique o nome ou crie-o manualmente em https://github.com/new."
                )
            return

        # Criar .gitignore automático se necessário
        self.create_gitignore()

        # Proteção automática contra arquivos grandes e proibidos antes do add
        self.auto_protect_large_files()

        repo_url = f"https://github.com/{self.github_user}/{repo_name}.git"
        
        if not (Path(self.current_dir) / ".git").exists():
            subprocess.run("git init", shell=True, cwd=self.current_dir)

        subprocess.run("git add .", shell=True, cwd=self.current_dir)
        subprocess.run("git branch -M main", shell=True, cwd=self.current_dir)

        subprocess.run(f"git remote remove origin 2>nul & git remote add origin {repo_url}", shell=True, cwd=self.current_dir)

        diff_res = subprocess.run("git diff --cached --quiet", shell=True, cwd=self.current_dir)
        
        cmds = []
        if diff_res.returncode != 0:
            cmds.append(f'git commit -m "{self.github_user} Initial"')
        
        cmds.append("git push -u origin main")

        full_cmd = " && ".join(cmds)
        self.run_git_cmd(full_cmd)

    def create_gitignore(self):
        gitignore_path = Path(self.current_dir) / ".gitignore"
        need_write = False
        if not gitignore_path.exists() or gitignore_path.stat().st_size == 0:
            need_write = True
        else:
            content = gitignore_path.read_text(encoding="utf-8", errors="ignore")
            if "venv" not in content or "node_modules" not in content or "*.exe" not in content or ".wwebjs_auth" not in content or "config.json" not in content:
                need_write = True

        if need_write:
            content = """# Python & Executables
venv/
env/
.env
__pycache__/
*.pyc
*.pyo
senha.txt
*.exe
build/
dist/

# Config & Secrets
config.json
secrets.json
*.key
*.pem

            # WhatsApp Web Auth & Cache / Node / Next.js
            node_modules/
            .next/
            .expo/
            .wwebjs_auth/
            .wwebjs_cache/
web-build/
android/app/build/
ios/Pods/

# IDEs
.DS_Store
Thumbs.db
.vscode/
.idea/
"""
            gitignore_path.write_text(content, encoding="utf-8")
            self.log_output("📄 Arquivo .gitignore criado/atualizado com sucesso (protegido contra arquivos grandes e confidenciais).\n", False)

    def action_new_branch(self):
        name, ok = QInputDialog.getText(self, "Nova Branch", "Digite o nome da branch:")
        if ok and name:
            self.run_git_cmd(f"git checkout -b {name}")

    def action_reset_menu(self):
        items = ["Reset leve (--soft HEAD~1)", "Reset HARD (--hard HEAD)"]
        item, ok = QInputDialog.getItem(self, "Resetar", "Escolha o tipo de reset:", items, 0, False)
        if not ok:
            return

        if "soft" in item:
            self.run_git_cmd("git reset --soft HEAD~1")
        elif "HARD" in item:
            reply = QMessageBox.warning(self, "Aviso", "O reset HARD apaga alterações locais não commitadas. Continuar?", QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply == QMessageBox.Yes:
                self.run_git_cmd("git reset --hard HEAD")

    def action_remove_cached(self):
        items = ["node_modules", "venv", "Outro arquivo/pasta personalizado"]
        item, ok = QInputDialog.getItem(self, "Remover Rastreamento", "Selecione o alvo:", items, 0, False)
        if not ok:
            return

        target = item
        if "Outro" in item:
            target, ok_t = QInputDialog.getText(self, "Personalizado", "Digite o nome exato da pasta/arquivo:")
            if not ok_t or not target:
                return

        cmd = f'git rm -r --cached {target}'
        self.run_git_cmd(cmd)
        self.create_gitignore()
        self.run_git_cmd(f'git commit -m "fix: remove {target} do rastreamento remoto" && git push')

    def action_clear_remote_history(self):
        reply = QMessageBox.warning(
            self, "Aviso Crítico",
            "Deseja zerar todo o histórico remoto do repositório? Isso criará um commit órfão único.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            cmd = 'git checkout --orphan temp_branch && git add . && git commit -m "Histórico zerado" && git branch -M main && git push origin main --force'
            self.run_git_cmd(cmd)

    def load_project_files(self):
        if hasattr(self, "lbl_gitignore_path"):
            self.lbl_gitignore_path.setText(f"📄 Caminho do .gitignore ativo: {Path(self.current_dir) / '.gitignore'}")

        self.file_list_widget.clear()
        if not os.path.exists(self.current_dir):
            return

        # Ler .gitignore atual para ver o que já está ignorado
        gitignore_path = Path(self.current_dir) / ".gitignore"
        ignored_patterns = set()
        if gitignore_path.exists():
            for line in gitignore_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    ignored_patterns.add(line.rstrip("/"))

        # Listar itens na raiz do projeto (pastas e arquivos)
        try:
            items = sorted(os.listdir(self.current_dir))
        except Exception as e:
            items = []

        for name in items:
            if name == ".git":
                continue
            
            full_path = Path(self.current_dir) / name
            is_dir = full_path.is_dir()
            display_name = f"📁 {name}/" if is_dir else f"📄 {name}"
            
            item = QListWidgetItem(display_name)
            item.setData(Qt.UserRole, name)
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            
            # Verificar se já está ignorado ou se é padrão (venv, node_modules, .next, etc.)
            prohibited_names = {
                "config.json", "secrets.json", ".env", "senha.txt", 
                ".wwebjs_auth", ".wwebjs_cache", "venv", ".venv", "venv_linux", 
                "env", "node_modules", "__pycache__", "dist", "build", ".next"
            }
            
            # Verificar se contém arquivos > 100MB
            has_large = False
            try:
                if full_path.is_file():
                    if full_path.stat().st_size > 100 * 1024 * 1024:
                        has_large = True
                elif full_path.is_dir() and name != ".git":
                    for p in full_path.rglob("*"):
                        if p.is_file():
                            if p.stat().st_size > 100 * 1024 * 1024:
                                has_large = True
                                break
            except Exception:
                pass

            should_ignore = name in ignored_patterns or f"{name}/" in ignored_patterns or name in prohibited_names or name.endswith(".exe") or has_large
            
            if should_ignore:
                item.setCheckState(Qt.Checked)
            else:
                item.setCheckState(Qt.Unchecked)
                
            self.file_list_widget.addItem(item)

    def save_gitignore_from_selection(self):
        gitignore_path = Path(self.current_dir) / ".gitignore"
        
        # Coletar itens marcados para ignorar e garantir remoção do cache git
        ignored_items = []
        untracked_names = []
        for i in range(self.file_list_widget.count()):
            item = self.file_list_widget.item(i)
            if item.checkState() == Qt.Checked:
                name = item.data(Qt.UserRole)
                full_path = Path(self.current_dir) / name
                if full_path.is_dir():
                    ignored_items.append(f"{name}/")
                else:
                    ignored_items.append(name)
                untracked_names.append(name)

        content = "# Gerenciado automaticamente pelo Git DGP\n" + "\n".join(ignored_items) + "\n"
        try:
            gitignore_path.write_text(content, encoding="utf-8")
            
            # Executar automaticamente git rm --cached para os itens marcados
            for name in untracked_names:
                try:
                    subprocess.run(f'git rm -r --cached "{name}"', shell=True, cwd=self.current_dir, capture_output=True)
                except Exception:
                    pass

            QMessageBox.information(self, "Sucesso", "✅ .gitignore atualizado e arquivos removidos do cache do Git com sucesso!")
            self.log_output("📄 .gitignore atualizado e `git rm --cached` executado automaticamente para os itens marcados.\n", False)
            if hasattr(self, "file_list_widget"):
                self.load_project_files()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao salvar .gitignore: {e}")

    def toggle_prohibited_files(self):
        prohibited_names = {
            "config.json", "secrets.json", ".env", "senha.txt", 
            ".wwebjs_auth", ".wwebjs_cache", "venv", ".venv", "venv_linux", 
            "env", "node_modules", "__pycache__", "dist", "build", ".next"
        }
        
        all_checked = True
        for i in range(self.file_list_widget.count()):
            item = self.file_list_widget.item(i)
            name = item.data(Qt.UserRole)
            full_path = Path(self.current_dir) / name
            has_large = False
            try:
                if full_path.is_file():
                    if full_path.stat().st_size > 100 * 1024 * 1024:
                        has_large = True
                elif full_path.is_dir() and name != ".git":
                    for p in full_path.rglob("*"):
                        if p.is_file():
                            if p.stat().st_size > 100 * 1024 * 1024:
                                has_large = True
                                break
            except Exception:
                pass

            if name in prohibited_names or name.endswith(".exe") or name.startswith(".wwebjs") or has_large:
                if item.checkState() == Qt.Unchecked:
                    all_checked = False
                    break
        
        new_state = Qt.Unchecked if all_checked else Qt.Checked
        
        for i in range(self.file_list_widget.count()):
            item = self.file_list_widget.item(i)
            name = item.data(Qt.UserRole)
            full_path = Path(self.current_dir) / name
            has_large = False
            try:
                if full_path.is_file():
                    if full_path.stat().st_size > 100 * 1024 * 1024:
                        has_large = True
                elif full_path.is_dir() and name != ".git":
                    for p in full_path.rglob("*"):
                        if p.is_file():
                            if p.stat().st_size > 100 * 1024 * 1024:
                                has_large = True
                                break
            except Exception:
                pass

            if name in prohibited_names or name.endswith(".exe") or name.startswith(".wwebjs") or has_large:
                item.setCheckState(new_state)
        
        action_str = "desmarcados" if all_checked else "marcados"
        self.log_output(f"🚨 Arquivos proibidos/sensíveis {action_str} na seleção do .gitignore.\n", False)


def main():
    app = QApplication(sys.argv)
    window = GitDgpWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
