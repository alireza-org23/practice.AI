# age = int(input("Enter Your Age: "))
# card = input("Are You Have Cart? ")

# if age >= 18 and card.lower().strip() == "yes" :
#     print("You Can Coming.")
# else:
#     print("You Cant Coming.")
#-------------------------------
# name = input("Enter Str: ")

# print(name.strip().replace(" ", ""))
# -------------------------------------------
# name = input("Enter Str: ")
# print("ba fasele", len(name), "bedoon fasele: ",len(name.strip().replace(" ", "")))
# -----------------------------------------
# world = "Python"
# print(world[1::2])
# --------------------------------------------
# name = input("Enter Palindrom: ")
# if name.lower().replace(" ", "") == name[::-1].lower().replace(" ", "") :
#     print("it is palindrom.")
# else:
#     print("it is not palindrom!")
# -----------------------------------------------
# name = input("Enter Str: ").replace(" ", "")
# if len(name) > 0 :
#     print(name[0])
# else:
#     print("متن خالی است.")
# -------------------------------------
# name = input("Enter Str: ").lower()
# if "python" in name :
#     print("its have python")
# else:
#     print("its not have python!")
# -----------------------------------------
# name = input("Enter Name: ")
# print(len(name.replace(" ", "")))
# ------------------------------------------
# score = float(input("Enter Score: "))
# if score > 20 or score < 0 :
#     print("نمره نا معتبر")
# elif score >= 18 :
#     print("عالی")
# elif score >= 10 :
#     print("قبول")
# else:
#     print("مردود")
# ------------------------------
# age = int(input("Enter Your Age: "))

# if age < 0 :
#     print("سن نامعتبر")
# elif age >= 18 :
#     print("بزرگسال")
# elif age >= 13 :
#     print("نوجوان")
# else:
#     print("کودک")
# -----------------------------
# age = int(input("Enter Your Age: "))

# if age < 0 :
#     print("سن نامعتبر")
# elif age < 13 :
#     print("کودک")
# elif age < 18 :
#     print("نوجوان")
# else:
#     print("بزرگسال")
# ----------------------------
# number = int(input("Enter Number: "))

# if number == 0 :
#     print("صفر")
# elif number < 0 :
#     print("منفی")
# else :
#     print("مثبت")
# if number % 2 == 0 :
#     print("زوج")
# ---------------------------
# name_student = input("Enter Name Stu: ").strip()
# scors = []
# while len(scors) < 3 :
#     score = float(input("Enter Score Stu: "))
#     scors.append(score)

# ave = sum(scors) / len(scors)

# if ave >= 18 :
#     a = "عالی"
#     print(f"name: {name_student}\naverage: {ave}\nvazeat: {a}")
# elif ave >= 10 :
#     b = "قبول"
#     print(f"name: {name_student}\naverage: {ave}\nvazeat: {b}")
# else:
#     c = "مردود"
#     print(f"name: {name_student}\naverage: {ave}\nvazeat: {c}")
# -------------------------------
# name = input("Enter Name: ").strip()
# numbers = []

# while len(numbers) < 3:
#     number = float(input("Enter Number: "))
#     numbers.append(number)

# sum_number = sum(numbers)
# min_number = min(numbers)
# max_number = max(numbers)
# sum_number_a = 0
# takhfif = 0

# if sum_number >= 500_000:
#     takhfif = (10 / 100) * sum_number
# sum_number_a = sum_number - takhfif

# print(f"name: {name}\nkamtarin{min_number}\nbishtarin{max_number}\nghabl takhfif: {sum_number}\ntakhfif: {takhfif}\ngheymat akhar: {sum_number_a}")
# ------------------------------------------------
# name_stu = input("Enter Name Stu: ").strip()
# scors = []

# while len(scors) < 4 :
#     score = float(input("Enter Score: "))
#     scors.append(score)


# scors_1 = scors.copy()
# scors_1.sort(reverse=True)
# scors_1.pop()
# ave = sum(scors_1) / len(scors_1)
# end_ave = 0
# score_free = 0


# if ave >= 15 :
#     score_free = (5 / 100) * ave
# end_ave = ave + score_free

# all = (name_stu, ave, score_free, end_ave, scors, scors_1)

# name, average, score_Free, end_average, list_asli, list_1 = all

# print(f"""name: {name}
# ave_1: {average}
# score free: {score_Free}
# end average: {end_average}
# nomre haye asli{list_asli}
# nomre haye estefade shode{list_1}""")
# ----------------------------------------
# name_movie = input("Enter Name Movie: ").strip()
# belit = []

# while len(belit) < 3 :
#     bay = int(input("Enter Number Bay: "))
#     if sum(belit) > 300 and bay > 100 :
#         print("We Cant Bay: ")
#     else:
#         belit.append(bay)
# ---------------------------------------------
# name = input("Enter Name R: ").strip()
# time = []


# while len(time) < 5 :
#     time_input = float(input("Enter Time: "))
#     time.append(time_input)


# number = set(time)
# tedad = len(number)
# time_1 = time.copy()
# time_1.sort()
# time_1.pop(0)
# time_1.pop()

# ave = sum(time_1) / len(time_1)

# if ave <= 30 :
#     x = "Good job"
# else:
#     x = "تحویل کند بود"

# names = (name, time, time_1, ave, x, tedad)
# n, t, t_1, a, x, tedad = names

# print(f"""
# nam: {n}
# time asli: {t}
# time jadid: {t_1}
# average: {a}
# vazeeat: {x}
# tedad zaman tahvil: {tedad}""")
# -----------------------------------
# delivery_times = [20, 35, 20, 35, 35]
# unique_times = set(delivery_times)

# print(len(delivery_times))  # 4 سفارش
# print(len(unique_times))    # 3 زمان متفاوت
# ---------------------------------------------
# name_class = input("Enter Name Book: ").strip()
# onvan = []

# while len(onvan) < 6 :
#     input_zhanr = input("Enter Zhanr: ").strip()
#     onvan.append(input_zhanr)

# set_book = set(onvan)
# tedad = len(set_book)

# if len(set_book) >= 4:
#     x = "tanavo khoob"
# else:
#     x = "tanavo kam!"

# tup = (name_class, onvan, tedad, x)
# n, b_z, t, vaz = tup

# print(f"""nam ketab: {n}
# zhanr ha: {b_z}
# tedad zhanr: {t}
# vazeeat emrooz: {vaz}""")
# -----------------------------------
# input_sec = int(input("Enter sec: "))

# min = input_sec // 60
# sec = input_sec % 60
# print(f"{min}--{sec}")
# ---------------------------
# gheymat = float(input("Enter Gheymat: "))
# tedad = int(input("Enter Tedad: "))

# gheymat_2 = gheymat * tedad + 12.5

# print(f"mablagh akhar: {gheymat_2}")
# -----------------------------------------
# age = int(input("Enter Your Age: "))
# code = input("Enter Your Code: ").strip().upper()

# if age >= 18 and code == "VIP":
#     print("ورود ویژه")
# elif age >= 18 and code != "VIP" :
#     print("ورودی عادی")
# else:
#     print("ورود ممنوع")
# ------------------------------------
# scores = [18, 12, 16, 12, 20]
# scores_1 = scores.copy()

# scores_1.pop(1)
# scores_1.sort(reverse=True)

# print(f"list_1: {scores}\nlist_2: {scores_1}")
# -----------------------------------
# books = ("شاهنامه", "گلستان", "بوستان", "گلستان", "بوستان", "مثنوی")
# avali,*dovomi,sevomi = books

# set_books = len(set(dovomi))

# print(f"onvan_1: {avali}\ntedad onvan: {set_books}\nonvan akhar{sevomi}")
# -----------------------------
# stock = {"شاهنامه": 3, "گلستان": 2, "بوستان": 5}

# input_name = input("Enter Onvan: ")

# for i in stock.keys():
#     if input_name == i:
#         print(i.values())
#     else:
#         print("0")
# ---------------------------
# adad_ha = []

# while True:
#     input_int = int(input("Enter Adad: "))
    
#     if input_int == 0:
#         break
#     if input_int > 0:
#         adad_ha.append(input_int)
#     else:
#         print("adad sahih va mosbat faghat...!")
#         continue

# print(sum(adad_ha))
# --------------------------------
# def average(a, b):
#     return (a + b) / 2

# ave = average(13, 18)
# print(ave)
# ------------------------------
# prices = {"tea": 8, "coffee": 15}
# input_name = input("Enter Name: ")

# print(prices.get(input_name, 99))
# --------------------------------
# stock = {"hamlet": 3, "macbeth": 2}
# input_name = input("Enter Name: ")

# print(stock.get(input_name, 0))
# ----------------------------
# name = input("Enter name: ").capitalize()

# match name[0]:
#     case "A" | "B" :
#         category = "lavazem tahrir"
#     case "C" :
#         category = "book"
#     case _:
#         category = "daste na moshakhas"

# x = name[-2:]
# print(f"{category} - {x}")
# --------------------------------------
# input_range = int(input("Give me range: ")) + 1 

# for i in range(1, input_range):
#     for g in range(i) :
#         print("*",end="")
#     print()
# ------------------------------------------
# number = int(input("tedad:"))

# for i in range(number):
#     name = input("Name: ").upper()
#     number_name = int(input("Number: "))
#     match name:
#         case "P":
#             x = "Pencil"
#         case "E":
#             x = "Eraser"
#         case _:
#             x = "Unknown"
#     print(x,end=": ")
#     for g in range(number_name):
#         print("*", end="")
#     print()
# ------------------------------------------
# code = input("Give me code: ").upper()
# ertefa = int(input("Ertefa: "))

# for i in range(ertefa):
#     match code:
#         case "S":
#             x = "*"
#         case "H":
#             x = "#"
#         case _:
#             x = "?"
#     for g in range(i):
#         print(x,end="")
#     print()
# --------------------------------
# number = []
# even = []
# while True:
#     number_input = int(input("Give me number: "))
#     if number_input == 0:
#         break
#     number.append(number_input)
#     if number_input % 2 == 0 and number_input > 0:
#         even.append(number_input)
# print(even)
# --------------------------------
# def ticket_price(age):
#     if age >= 65:
#         return 60000
#     elif age >= 12:
#         return 80000
#     else:
#         return 50000

# age = int(input("Give me age: "))
# res = ticket_price(age)
# print(res)
# -------------------------------------
# shopping_list = ["bread", "milk"]
# current_list = shopping_list
# backup_list = shopping_list.copy()

# current_list.append("cheese")
# backup_list.pop()

# print(shopping_list)
# print(current_list)
# print(backup_list)
# -----------------------------
# import math

# res = math.sqrt(81)
# print(res)
# ------------------
# import math

# number = 13
# car = number / 4
# print(math.ceil(car))
# ----------------------------
# import math 

# pic = 29
# safhe = pic / 6
# print(math.ceil(safhe))
# ------------------------------------
# from math import ceil as round_up

# pic = 29
# safhe = pic / 6
# print(round_up(safhe))
# -------------------------
# from math import sqrt as find_side

# total = 196
# print(find_side(total))
# -----------------------------
import calculator

print(calculator.multiply(4, 6))