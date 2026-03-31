import psutil
import tkinter as tk

UPDATE_MS = 2000

def main():
    root = tk.Tk()
    root.title("Мониторинг ресурсов")
    root.geometry("420x220")
    root.configure(bg="white")

    title = tk.Label(root, text="Мониторинг CPU / RAM / Диск", font=("Arial", 14, "bold"), bg="white")
    title.pack(pady=10)

    info_label = tk.Label(root, text="Нажмите 'Старт'", font=("Arial", 12), bg="white", justify=tk.LEFT)
    info_label.pack(pady=10)

    status_label = tk.Label(root, text="Остановлено", font=("Arial", 10), bg="white", fg="red")
    status_label.pack()

    running = {"value": False}

    def update_metrics():
        if not running["value"]:
            return

        cpu = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent
        info_label.config(text=f"CPU: {cpu:.1f}%\nПамять: {memory:.1f}%\nДиск: {disk:.1f}%")
        root.after(UPDATE_MS, update_metrics)

    def start_monitor():
        if running["value"]:
            return
        running["value"] = True
        status_label.config(text="Работает", fg="green")
        psutil.cpu_percent(interval=None)
        update_metrics()

    def stop_monitor():
        running["value"] = False
        status_label.config(text="Остановлено", fg="red")

    button_frame = tk.Frame(root, bg="white")
    button_frame.pack(pady=10)

    tk.Button(button_frame, text="Старт", width=12, command=start_monitor, bg="#3498db", fg="white").pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Стоп", width=12, command=stop_monitor, bg="#e67e22", fg="white").pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="Выход", width=12, command=root.destroy, bg="#e74c3c", fg="white").pack(side=tk.LEFT, padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
