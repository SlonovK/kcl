import tkinter as tk
from datetime import datetime

class Payment:
    def __init__(self, name, amount, bank, account, inn):
        self.name = name
        self.amount = amount
        self.bank = bank
        self.account = account
        self.inn = inn
        self.datetime = None
    def get_details(self):
        text = "Платёж: " + self.name + "\n"
        text += "Сумма: " + str(self.amount) + " руб.\n"
        text += "Банк: " + self.bank + "\n"
        text += "Счёт: " + self.account + "\n"
        text += "ИНН: " + self.inn
        return text
    def get_line(self):
        return self.datetime.strftime("%d.%m.%Y %H:%M") + "  " + \
               self.name + "  " + str(self.amount) + " руб."
    
root = tk.Tk()
root.title("График платежей компании")
root.geometry("820x420")
payment_types = [
    Payment("Аренда офиса", 85000, "Сбербанк", "40702810123450000123", "7701000001"),
    Payment("Зарплата", 420000, "ВТБ", "40702810123450000124", "7701000002"),
    Payment("Коммунальные услуги", 12500, "Альфа-Банк", "40702810123450000125", "7701000003"),
    Payment("Налоги", 68000, "Сбербанк", "40702810123450000126", "7701000004"),
]
scheduled = []
tk.Label(root, text="Виды платежей (двойной щелчок):").grid(row=0, column=0, sticky="w", padx=5)
list_types = tk.Listbox(root, width=40, height=15)
list_types.grid(row=1, column=0, padx=5, pady=5)
for p in payment_types:
    list_types.insert(tk.END, p.name + " - " + str(p.amount) + " руб.")
lbl_details = tk.Label(root, text="Реквизиты: ", justify="left", anchor="nw")
lbl_details.grid(row=2, column=0, sticky="w", padx=5)
tk.Label(root, text="Запланированные платежи:").grid(row=0, column=1, sticky="w", padx=5)
list_schedule = tk.Listbox(root, width=50, height=15)
list_schedule.grid(row=1, column=1, padx=5, pady=5)
lbl_total = tk.Label(root, text="Итого: 0 руб.")
lbl_total.grid(row=2, column=1, sticky="e", padx=5)
def show_schedule():
    scheduled.sort(key=lambda p: p.datetime)
    list_schedule.delete(0, tk.END)
    for p in scheduled:
        list_schedule.insert(tk.END, p.get_line())
    total = 0
    for p in scheduled:
        total += p.amount
    lbl_total.config(text="Итого: " + str(total) + " руб.")

def open_dialog(payment):
    win = tk.Toplevel(root)
    win.title("Дата и время платежа")

    tk.Label(win, text=payment.get_details(), justify="left").pack(anchor="w", padx=10, pady=5)

    tk.Label(win, text="Дата и время исполнения:").pack()
    frame = tk.Frame(win)
    frame.pack(pady=5)

    day = tk.Spinbox(frame, from_=1, to=31, width=3)
    month = tk.Spinbox(frame, from_=1, to=12, width=3)
    year = tk.Spinbox(frame, from_=2025, to=2030, width=5)
    hour = tk.Spinbox(frame, from_=0, to=23, width=3)
    minute = tk.Spinbox(frame, from_=0, to=59, width=3)

    day.pack(side="left")
    tk.Label(frame, text=".").pack(side="left")
    month.pack(side="left")
    tk.Label(frame, text=".").pack(side="left")
    year.pack(side="left")
    tk.Label(frame, text="    ").pack(side="left")
    hour.pack(side="left")
    tk.Label(frame, text=":").pack(side="left")
    minute.pack(side="left")

    now = datetime.now()
    for sp, val in [(day, now.day), (month, now.month), (year, now.year),
                    (hour, 10), (minute, 0)]:
        sp.delete(0, "end")
        sp.insert(0, str(val))

    def ok():
        payment.datetime = datetime(int(year.get()), int(month.get()),
                                    int(day.get()), int(hour.get()), int(minute.get()))
        scheduled.append(payment)
        show_schedule()
        win.destroy()

    tk.Button(win, text="Запланировать", command=ok).pack(pady=5)
    win.grab_set()
    win.wait_window()

def on_click(event):
    sel = list_types.curselection()
    if not sel:
        return
    p = payment_types[sel[0]]

    lbl_details.config(text=p.get_details())

    new_payment = Payment(p.name, p.amount, p.bank, p.account, p.inn)
    open_dialog(new_payment)

list_types.bind("<Double-1>", on_click)

root.mainloop()