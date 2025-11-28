import subprocess
import datetime
import sys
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

    def commit_changes(self, message):
        """Өзгерістерді commit және push жасау"""
        self.ensure_repo()

        # Файлдарды қосу
        code, out, err = self.run_git_command("git add .")
        if code != 0:
            print(f"❌ git add қатесі: {err}")
            return

        # Commit жасау
        code, out, err = self.run_git_command(f'git commit -m "{message}"')
        if code != 0:
            print(f"❌ git commit қатесі: {err}")
            return
        else:
            print(f"✅ Commit жасалды: {message}")

        # Push жасау
        code, out, err = self.run_git_command("git push")
        if code != 0:
            print(f"❌ git push қатесі: {err}")
        else:
            print("🚀 Өзгерістер қашықтағы репозиторийге жіберілді!")

# -------------------------------
# Мысал қолдану
if __name__ == "__main__":
    repo_path = "."  # ағымдағы папка
    git = GitAutomation(repo_path)

    # Commit хабарламасы (уақытпен бірге)
    message = f"Автоматты commit: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

    git.commit_changes(message)

    # Веб-сайтқа шығару орнына біз жай ғана экранға шығарамыз
    print(f"🌐 Commit хабарламасы: {message}")
