import subprocess
import datetime
import os

class GitAutomation:
    def __init__(self, repo_path="."):
        self.repo_path = repo_path

    def run_git_command(self, command):
        """Git командасын орындау және нәтижесін қайтару"""
        result = subprocess.run(
            command,
            cwd=self.repo_path,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        return result.returncode, result.stdout.strip(), result.stderr.strip()

    def ensure_repo(self):
        """Егер Git репозиторий болмаса, git init жасау"""
        code, _, _ = self.run_git_command("git rev-parse --is-inside-work-tree")
        if code != 0:
            print("⚠️ Git репозиторий табылмады. Жаңа репозиторий жасалуда...")
            self.run_git_command("git init")

    def commit_changes(self, message, remote_url=None):
        """Өзгерістерді commit және push жасау"""
        self.ensure_repo()

        # Git конфигурациясын тексеру
        code, name, _ = self.run_git_command("git config user.name")
        code2, email, _ = self.run_git_command("git config user.email")
        if not name or not email:
            print("❌ Git конфигурациясы жоқ. Орнату керек:")
            print('   git config --global user.name "Атың"')
            print('   git config --global user.email "email@мысал.com"')
            return

        # Өзгерістер бар-жоғын тексеру
        code, status, _ = self.run_git_command("git status --porcelain")
        if not status:
            print("ℹ️ Commit жасайтын өзгеріс жоқ.")
            return

        # Файлдарды қосу
        code, _, err = self.run_git_command("git add .")
        if code != 0:
            print(f"❌ git add қатесі: {err}")
            return

        # Commit жасау
        code, _, err = self.run_git_command(f'git commit -m "{message}"')
        if code != 0:
            print(f"❌ git commit қатесі: {err}")
            return
        else:
            print(f"✅ Commit жасалды: {message}")

        # Remote тексеру
        code, out, _ = self.run_git_command("git remote -v")
        if "origin" not in out and remote_url:
            self.run_git_command(f"git remote add origin {remote_url}")
            self.run_git_command("git branch -M main")
            print("🔗 Remote origin қосылды.")

        # Push жасау
        code, _, err = self.run_git_command("git push -u origin main")
        if code != 0:
            print(f"❌ git push қатесі: {err}")
        else:
            print("🚀 Өзгерістер GitHub-қа жіберілді!")

# -------------------------------
# Мысал қолдану
if __name__ == "__main__":
    repo_path = "."  # ағымдағы папка
    git = GitAutomation(repo_path)

    # Commit хабарламасы (уақытпен бірге)
    message = f"Автоматты commit: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

    # GitHub репозиторий URL-ін енгіз
    remote_url = "https://github.com/username/myrepo.git"

    git.commit_changes(message, remote_url)

    print(f"🌐 Commit хабарламасы: {message}")
