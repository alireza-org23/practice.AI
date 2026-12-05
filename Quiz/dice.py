# from random import randint as tas

# tas_1 = tas(1, 6)
# tas_2 = tas(1, 6)
# total = tas_1 + tas_2

# print(tas_1)
# print(tas_2)
# print(total)
# --------------------------
# import random

# food = ["berger", "pizza", "sandwich"]

# print(random.choice(food))
# --------------------------------
# import random

# names = ["alireza", "mhmd", "mehti", "ali"]
# names_1 = names.copy()
# random.shuffle(names_1)
# print(names_1)
# print(names)
# ---------------------------------------
# import random

# bank = ["a?", "b?", "c?", "d?", "f?"]
# bank_1 = bank.copy()
# random.shuffle(bank_1)

# soal_1 = bank_1[0]
# soal_2 = bank_1[1]
# soal_3 = bank_1[2]

# print(f"soal 1: {soal_1}\nsoal 2: {soal_2}\nsoal 3: {soal_3}")
#---------------------------------
# from datetime import datetime

# current_time = datetime.now()
# h_time = current_time.hour

# if h_time < 12:
#     print("Gm")
# else:
#     print("Gd")
# ----------------------------
# from datetime import datetime

# now = datetime.now()
# print(f"زمان ثبت سفارش: {now.strftime("%Y-%m-%d %H:%M")}")
# ------------------------------
# from datetime import datetime

# now = datetime.now()

# h_time = now.hour

# if h_time < 18:
#     res = "باز"
# else:
#     res = "بسته"

# print(f"{now.strftime("%d/%m/%Y")}\n{res}")
# -----------------------------
# class player :
#     def __init__(self, name):
#         self.name = name
#         self.score = 0
#     def add_score(self, points):
#         self.score += points
        

# ali = player("علی")
# ali.add_score(2)
# ali.add_score(3)
# sara = player("سارا")
# print(ali.score, sara.score)
# -----------------------------
# class wallet:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score
    
#     def spend(self, cash):
#         self.score -= cash

# alireza = wallet("علیرضا", 100)
# mhmd = wallet("محمد", 50)
# alireza.spend(30)
# mhmd.score = 80
# print(alireza.score, mhmd.score)
# ----------------------------------
# class book:
#     def __init__(self, title, number):
#         self.title = title
#         self.number = number

#     def turn_pages(self, total):
#         self.number += total

# book_1 = book("گلستان", 10)
# book_2 = book("بوستان", 25)
# book_1.turn_pages(4)
# print(f"""{book_1.title}: {book_1.number}
# {book_2.title}: {book_2.number}""")
# -------------------------------
# class contact:
#     def __init__(self, name, phone):
#         self.name = name
#         self.phone = phone
    
#     def change_number(self, new_phone):
#         self.phone = new_phone

# number_1 = contact("alireza", 919)
# number_2 = contact("mhmd", 912)
# number_1.change_number(991)
# print(f"""{number_1.name}: {number_1.phone}
# {number_2.name}: {number_2.phone}""")
# ----------------------------------------------
