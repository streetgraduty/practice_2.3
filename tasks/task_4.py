import requests
import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox

BASE_URL = "https://api.github.com"
REQUEST_TIMEOUT = 10

def get_user_profile(username):
    try:
        response = requests.get(f"{BASE_URL}/users/{username}", timeout=REQUEST_TIMEOUT)
        
        if response.status_code == 404:
            return False, f"Пользователь '{username}' не найден."
        elif response.status_code != 200:
            return False, f"Ошибка при получении данных. Код: {response.status_code}"
        
        user_data = response.json()
        lines = [
            f"ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ: {user_data.get('login', 'N/A')}",
            f"Имя: {user_data.get('name', 'Не указано')}",
            f"Ссылка на профиль: {user_data.get('html_url', 'N/A')}",
            f"Количество репозиториев: {user_data.get('public_repos', 0)}",
            f"Количество подписчиков: {user_data.get('followers', 0)}",
            f"Количество подписок: {user_data.get('following', 0)}",
            f"Биография: {user_data.get('bio', 'Не указана')}",
        ]
        return True, "\n".join(lines)
        
    except requests.RequestException as e:
        return False, f"Ошибка подключения: {e}"

def get_user_repos(username):
    try:
        response = requests.get(f"{BASE_URL}/users/{username}/repos", 
                               params={"per_page": 100, "sort": "updated"},
                               timeout=REQUEST_TIMEOUT)
        
        if response.status_code == 404:
            return False, f"Пользователь '{username}' не найден."
        elif response.status_code != 200:
            return False, f"Ошибка при получении данных. Код: {response.status_code}"
        
        repos = response.json()
        
        if not repos:
            return True, f"У пользователя '{username}' нет публичных репозиториев."

        lines = [f"РЕПОЗИТОРИИ ПОЛЬЗОВАТЕЛЯ: {username}", ""]
        for repo in repos:
            lines.extend([
                f"{repo.get('name', 'N/A')}",
                f"   Ссылка: {repo.get('html_url', 'N/A')}",
                f"   Описание: {repo.get('description', 'Нет описания')}",
                f"   Язык: {repo.get('language', 'Не указан')}",
                f"   Видимость: {'Публичный' if not repo.get('private') else 'Приватный'}",
                f"   Ветка по умолчанию: {repo.get('default_branch', 'N/A')}",
                f"   Звёзды: {repo.get('stargazers_count', 0)}",
                "-" * 50,
            ])
        lines.append(f"Всего репозиториев: {len(repos)}")
        return True, "\n".join(lines)
        
    except requests.RequestException as e:
        return False, f"Ошибка подключения: {e}"

def search_repositories(query):
    try:
        response = requests.get(f"{BASE_URL}/search/repositories", 
                               params={"q": query, "per_page": 10, "sort": "stars"},
                               timeout=REQUEST_TIMEOUT)
        
        if response.status_code != 200:
            return False, f"Ошибка при поиске. Код: {response.status_code}"
        
        search_data = response.json()
        repos = search_data.get('items', [])
        
        if not repos:
            return True, f"По запросу '{query}' ничего не найдено."

        lines = [
            f"РЕЗУЛЬТАТЫ ПОИСКА: {query}",
            f"Найдено репозиториев: {search_data.get('total_count', 0)}",
            "",
        ]
        for i, repo in enumerate(repos, 1):
            lines.extend([
                f"{i}. {repo.get('name', 'N/A')}",
                f"   Владелец: {repo.get('owner', {}).get('login', 'N/A')}",
                f"   Ссылка: {repo.get('html_url', 'N/A')}",
                f"   Описание: {repo.get('description', 'Нет описания')}",
                f"   Язык: {repo.get('language', 'Не указан')}",
                f"   Звёзды: {repo.get('stargazers_count', 0)}",
                "-" * 50,
            ])
        return True, "\n".join(lines)
        
    except requests.RequestException as e:
        return False, f"Ошибка подключения: {e}"

def main():
    root = tk.Tk()
    root.title("GitHub API (Tkinter)")
    root.geometry("980x620")

    username_var = tk.StringVar()
    query_var = tk.StringVar()

    top = tk.Frame(root)
    top.pack(fill=tk.X, padx=10, pady=10)

    tk.Label(top, text="Пользователь:").pack(side=tk.LEFT)
    tk.Entry(top, textvariable=username_var, width=24).pack(side=tk.LEFT, padx=5)
    tk.Button(top, text="Профиль", command=lambda: run_profile()).pack(side=tk.LEFT, padx=5)
    tk.Button(top, text="Репозитории", command=lambda: run_repos()).pack(side=tk.LEFT, padx=5)

    tk.Label(top, text="Поиск:").pack(side=tk.LEFT, padx=(15, 5))
    tk.Entry(top, textvariable=query_var, width=24).pack(side=tk.LEFT, padx=5)
    tk.Button(top, text="Искать", command=lambda: run_search()).pack(side=tk.LEFT, padx=5)
    tk.Button(top, text="Очистить", command=lambda: output.delete("1.0", tk.END)).pack(side=tk.LEFT, padx=5)

    output = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 10))
    output.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

    def write(text):
        output.insert(tk.END, text + "\n\n")
        output.see(tk.END)

    def run_profile():
        username = username_var.get().strip()
        if not username:
            messagebox.showwarning("Ошибка", "Введите имя пользователя.")
            return
        ok, text = get_user_profile(username)
        write(text if ok else f"Ошибка: {text}")

    def run_repos():
        username = username_var.get().strip()
        if not username:
            messagebox.showwarning("Ошибка", "Введите имя пользователя.")
            return
        ok, text = get_user_repos(username)
        write(text if ok else f"Ошибка: {text}")

    def run_search():
        query = query_var.get().strip()
        if not query:
            messagebox.showwarning("Ошибка", "Введите запрос для поиска.")
            return
        ok, text = search_repositories(query)
        write(text if ok else f"Ошибка: {text}")

    root.mainloop()

if __name__ == "__main__":
    main()