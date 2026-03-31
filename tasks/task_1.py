import requests
import tkinter as tk
from tkinter import ttk

# --- Логика проверки одного сайта ---
def check_url(url):
    color = "red"
    status = "не доступен"
    code = "-"

    try:
        resp = requests.get(url, timeout=6)
        code = resp.status_code

        if code == 200:
            status = "✅ Доступен"
            color = "green"
        elif code == 404:
            status = "🚫 Страница не найдена"
        elif code == 403:
            status = "🚫 Доступ запрещён"
        elif 200 <= code < 400:
            status = "✅ Доступен"
            color = "green"
        elif code >= 500:
            status = "🚫 Проблемы сервера"
    except requests.exceptions.RequestException:
        status = "🚫 Сетевая ошибка"

    return {"url": url, "status": status, "code": code, "color": color}

# --- Главное окно приложения ---
def main():
    # Создание окна
    root = tk.Tk()
    root.title("Мониторинг сайтов")
    root.geometry("820x500") 
    root.resizable(True, True)
    root.configure(bg="white")  # Белый фон окна

    # Светлая тема для таблицы
    style = ttk.Style()
    style.theme_use("default")  # Светлая тема
    style.configure("Treeview", background="white", fieldbackground="white", foreground="black")

    # Верхняя панель с заголовком
    title_frame = tk.Frame(root, bg="#2c3e50", height=80)
    title_frame.pack(fill=tk.X)  # Растягиваем на всю ширину
    title_frame.pack_propagate(False)
    tk.Label(title_frame, text="🌐 Мониторинг доступности сайтов", 
             font=("Arial", 18, "bold"), bg="#2c3e50", fg="white").pack(expand=True)

    # Нижняя панель с кнопками
    button_frame = tk.Frame(root, bg="lightgray")
    button_frame.pack(fill=tk.X, padx=10, pady=10)  # По ширине окна

    check_button = tk.Button(button_frame, text="🔄 Проверить сайты", 
                             state=tk.NORMAL, font=("Arial", 12, "bold"),
                             bg="#3498db", fg="white", padx=20, pady=5,
                             cursor="hand2")
    check_button.pack(side=tk.LEFT, padx=20, pady=10)  # Отступы

    exit_button = tk.Button(button_frame, text="🚪 Выход", 
                              command=root.quit, font=("Arial", 12, "bold"),
                              bg="#e74c3c", fg="white", padx=20, pady=5,
                              cursor="hand2")
    exit_button.pack(side=tk.LEFT, padx=20, pady=10)  # Отступы

    # Центральная панель с таблицей
    table_frame = tk.Frame(root, bg="lightgray")  # Легче видеть границы
    table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))  # Растяжение

    scrollbar = ttk.Scrollbar(table_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    columns = ("URL", "Статус", "Код ответа")
    tree = ttk.Treeview(table_frame, columns=columns, show="headings",
                       yscrollcommand=scrollbar.set, height=12)
    scrollbar.config(command=tree.yview)

    tree.heading("URL", text="🌐 URL")
    tree.heading("Статус", text="📊 Статус")
    tree.heading("Код ответа", text="🔢 Код ответа")

    tree.column("URL", width=450)
    tree.column("Статус", width=150)
    tree.column("Код ответа", width=120)

    tree.pack(fill=tk.BOTH, expand=True)  # Растяжение таблицы

    tree.tag_configure("green", foreground="#00AA00")
    tree.tag_configure("red", foreground="red")

    # Статусная строка внизу
    status_label = tk.Label(root, text="Готово к проверке", 
                           font=("Arial", 9), relief=tk.SUNKEN, anchor=tk.W)
    status_label.pack(side=tk.BOTTOM, fill=tk.X, ipadx=10, ipady=5)  # Внутренние отступы

    # Логика взаимодействия
    def on_check_click():
        # Очистка таблицы и статуса
        for row in tree.get_children():
            tree.delete(row)
        status_label.config(text="Проверка...", foreground="orange")
        check_button.config(state=tk.DISABLED)

        # Список адресов для проверки
        urls_to_check = [
            "https://github.com/",
            "https://www.binance.com/en",
            "https://tomtit.tomsk.ru/",
            "https://jsonplaceholder.typicode.com/",
            "https://moodle.tomtit-tomsk.ru/"
        ]
        
        for url in urls_to_check:
            status_label.config(text=f"Проверяем: {url}", foreground="orange")
            root.update_idletasks()

            item = check_url(url)
            tree.insert("", "end", values=(item["url"], item["status"], item["code"]), tags=(item["color"],))
            root.update_idletasks()

        check_button.config(state=tk.NORMAL)
        status_label.config(text="Проверка завершена!", foreground="green")
            
    # Привязываем кнопку к действию
    check_button.config(command=on_check_click)
    
    # Главный цикл приложения
    root.mainloop()

# Запуск программы
if __name__ == "__main__":
    main()