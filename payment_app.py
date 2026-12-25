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
