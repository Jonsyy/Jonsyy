import subprocess
import datetime

class GitAutomation:
    def __init__(self, repo_path="."):
        self.repo_path = repo_path

    def run_git_command(self, command):
        """Запуск Git-команды и возврат результата"""
        result = subprocess.run(
            command,
            cwd=self.repo_path,
            shell=True,              # важно для Windows
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print(f"✅ {command} выполнено успешно")
            print(result.stdout)
        else:
            print(f"❌ Ошибка при выполнении: {command}")
            print(result.stderr)
        return result.returncode

    def commit_changes(self, message):
        """Добавить, закоммитить и отправить изменения"""
        # Проверка, есть ли репозиторий
        if self.run_git_command("git rev-parse --is-inside-work-tree") != 0:
            print("⚠️ Репозиторий не найден, создаём новый...")
            self.run_git_command("git init")

        # Добавляем файлы
        self.run_git_command("git add .")

        # Делаем commit
        self.run_git_command(f'git commit -m "{message}"')

        # Отправляем на сервер
        self.run_git_command("git push origin main")

# -------------------------------
if __name__ == "__main__":
    repo_path = r"C:\Users\abues\OneDrive\Desktop\abu2004"  # путь к вашему репозиторию
    git = GitAutomation(repo_path)

    message = f"Автоматический commit: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    git.commit_changes(message)

    print(f"🌐 Commit сообщение: {message}")
