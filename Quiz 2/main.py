import Functions as Fun
from datetime import datetime

# kharj = []

# for item in range(3):
#     input_number = int(input(Fun.fa("هزینه ی خود را ثبت کنید: ")))
#     kharj.append(input_number)

# sum_list = sum(kharj)
# print(Fun.fa(f"جمع کل به تومان: {sum_list}"))
# --------------------------------------
# list1 = []
# time30 = 0

# for item in range(3):
#     input_time = int(input(Fun.fa("امروز چند دقیقه مطالعه داشتید؟")))
#     list1.append(input_time)
#     if input_time >= 30:
#         time30 += 1

# sum_list1 = sum(list1)

# print(Fun.fa(f"مجموع دقیقه های مطالعه شما در 3 روز برابر است با {sum_list1}"))


# print(Fun.fa(f"شما {time30} روز بیشتر از 30 دقیقه مطالعه داشتید."))
# -----------------------------------------------
# list1 = []
# total = 0

# for item in range(3):
    
#     while True:
#         input_number = int(input(Fun.fa("تعداد کالا را وارد کنید: ")))
#         if input_number in range(1, 11):
#             list1.append(input_number)
#             if input_number >= 5:
#                 total += 1
#             break
#         else:
#             print(Fun.fa("لطفا تعداد معتبر وارد کنید!"))
#             continue

# sum_list1 = sum(list1)

# print(Fun.fa(f"مجموع کالا های شما {sum_list1} و شما {total} بسته با حداقل 5 کالا دارید."))
# ----------------------------------------------
# list1 = []
# total = 0

# for item in range(3):
#     
#     while True:
#         try:
#             input_score = int(input(Fun.fa("امتیاز را وارد کنید: ")))
#         except ValueError:
#             print(Fun.fa("لطفا عدد وارد کنید!"))
#             continue
# 
#         if input_score in range(1, 6):
#             list1.append(input_score)
#             if input_score >= 4:
#                 total += 1
#             break
#         else:
#             print(Fun.fa("تعداد معتبر وارد کنید!"))

# sum_list1 = sum(list1)

# print(Fun.fa(f"مجموع امتیاز ها {sum_list1} و تعداد نفرات با حداقل 4 امتیاز {total} است."))
# ----------------------------------
# list1 = []
# total = 0

# while True:
#     input_time = input(Fun.fa("زمان تحویل را وارد کنید: ")).lower()
#     if input_time == 'q':
#         print(Fun.fa("برنامه به اتمام رسید."))
#         break
#     else:
#         try:
#             input_time = int(input_time)
#         except ValueError:
#             print(Fun.fa("لطفا عدد وارد کنید!"))
#             continue
#         if input_time in range(1, 121):
            
#             list1.append(input_time)
#             if input_time <= 30:
#                 total += 1
            
#         else:
#             print(Fun.fa("لطفا عدد معتبر وارد کنید!"))
#             continue

# if not list1:
#     print(Fun.fa("هنوز سفارشی ثبت نشده!"))
# else:
#     sum_list1 = sum(list1)

#     print(Fun.fa(f"""مجموع دقیقه ها: {sum_list1}
#     تعداد سفارش هایی که حداکثر 30 دقیقه طول کشیده: {total}"""))
# ---------------------------------------------------
# list1 = []
# total = 0

# while True:
#     Fun.Sports_Menu()
#     try:
#         input_menu = int(input(Fun.fa("درخواست خود را وارد کنید: ")))
#     except ValueError:
#         print(Fun.fa("لطفا عدد وارد کنید!"))
#         continue
#     if input_menu in (1, 2, 3):
#         if input_menu == 1:
#             while True:
#                 print(Fun.fa("با q میتوانید خارج بشید."))
#                 input_time = input(Fun.fa("تایم تمرین خود را وارد کنید: ")).lower().strip()
#                 if input_time == 'q':
#                     break
#                 try:
#                     input_time = int(input_time)
#                 except ValueError:
#                     print(Fun.fa("لطفا عدد وارد کنید!"))
#                     continue
#                 if input_time in range(1, 181):
#                     print(Fun.fa("ثبت شد."))
#                     list1.append(input_time)
#                     if input_time >= 30:
#                         total += 1
#                     break
#                 else:
#                     print(Fun.fa("لطفا تعداد معتبر وارد کنید!"))
#                     continue
#         elif input_menu == 2:
#             if not list1:
#                 print(Fun.fa("هنوز گزارشی ثبت نشده!"))
#                 continue
#             else:
#                 sum_list1 = sum(list1)
#                 print(Fun.fa(f"""مجموع دقیقه های تمرین: {sum_list1}
#                 تعداد تمرین هایی با حداقل 30 دقیقه: {total}"""))
            
#         elif input_menu == 3:
#             print(Fun.fa("خدا نگهدار..."))
#             break
#     else:
#         print(Fun.fa("لطفا عدد معتبر وارد کنید!"))
#         continue
# ----------------------------------------
# movies = []

# while len(movies) < 2:
#     input_name = input(Fun.fa("اسم فیلم را وارد کنید: "))
#     while True:
#         try:
#             input_time = int(input(Fun.fa("تایم فیلم را وارد کنید: ")))
#             break
#         except ValueError:
#             print(Fun.fa("لطفا عدد وارد کنید!"))
#             continue
#     movies.append({input_name: input_time})

# sum_movies = 0
# for item in movies:
#     for name, duration in item.items():
#         sum_movies += duration
#         print(Fun.fa(f"{name} : {duration}"))
# print(Fun.fa(f"مجموع: {sum_movies} دقیقه"))
# ---------------------------------------------
# books = []
# total = 0

# while len(books) < 3:
#     input_name = input(Fun.fa("لطفا اسم کتاب را وارد کنید: "))
#     while True:
#         try:
#             input_number = int(input(Fun.fa("لطفا تعداد امانت را وارد کنید: ")))
#             if input_number >= 5:
#                 total += 1
#             if input_number < 0:
#                 print(Fun.fa("لطفا عدد صحیح وارد کنید!"))
#                 continue
#             break
#         except ValueError:
#             print(Fun.fa("لطفا عدد وارد کنید!"))
#             continue
#     books.append({input_name: input_number})

# sum_books = 0
# for item in books:
#     for name, number in item.items():
#         sum_books += number
#         print(Fun.fa(f"{name} : {number}"))
# print(Fun.fa(f"""مجموع امانت ها: {sum_books}
# تعداد ثبت حداقل 5 امانت: {total}"""))
# -------------------------------------