import arabic_reshaper
from bidi.algorithm import get_display

def fa(text):
    display_text = get_display(arabic_reshaper.reshape(text))
    return display_text


# input_age = input("عدد وارد کنید: ")
# try:
#     input_age = int(input_age)
# except ValueError:
#     print("لطفا عدد وارد کنید!")
# else:
#     print(f"عدد وارد شده: {input_age}")
# finally:
#     print("بررسی ورودی تمام شد.")
# --------------------------------------
# number = int(input("یک عدد نامنفی وارد کنید: "))

# if number < 0:
#     raise ValueError("عدد منفی مجاز نیست!")

# print(f"عدد پذیرفته شد: {number}")
# -------------------------------
# divisor = int(input("مقسوم علیه را وارد کن: "))
# print(12 / divisor)
# ---------------------------
# try:
#     divisor = int(input("مقسوم علیه را وارد کن: "))
#     print(12 / divisor)
# except ValueError:
#     print("یه عدد صحیح وارد کن!")
# except ZeroDivisionError:
#     print("تقسیم بر 0 ممکن نیست!")
# -------------------------------------
# x = 12000
# try:
#     number = int(input(fa("تعداد بلیط را وارد کنید: ")))
#     if number <= 0:
#         raise ValueError
# except ValueError:
#     print(fa("یک عدد صحیح بزرگ تر از 0 وارد کنید!"))
# else:
#     print(fa(f"قیمت کل بلیط ها: {x * number}"))
# finally:
#     print(fa("بررسی سفارش به اتمام رسید."))
# ------------------------------------
# try:
#     divisor = int(input(fa("مقسوم علیه را وارد کن: ")))
#     print(12 / divisor)
# except Exception as error:
#     print(error)
# -------------------------------
# try:
#     divisor = int(input(fa("مقسوم علیه را وارد کن: ")))
#     print(12 / divisor)
# except:
#     print()
#     print("You have an error.")
# -------------------------------
try:
    divisor = int(input(fa("مقسوم علیه را وارد کن: ")))
    print(12 / divisor)
except Exception:
    print()
    print("You have an error.")