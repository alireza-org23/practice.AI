import arabic_reshaper
from bidi.algorithm import get_display




def fa(text):
    display_text = get_display(arabic_reshaper.reshape(text))
    return display_text



def menu():
    print(fa("1) ثبت هزینه"))
    print(fa("1) نمایش گزارش"))
    print(fa("3) خروج"))

def Sports_Menu():
    print(fa("1) ثبت تمرین"))
    print(fa("2) نمایش گزارش"))
    print(fa("3) خروج"))

def Cinema_Menu():
    print(fa("1) ثبت سانس"))
    print(fa("2) گزارش"))
    print(fa("3) خروج"))

def Register():
    print(fa("به ثبت سانس خوش آمدید."))
    print()
    while True:
        input_name = input(fa("لطفا نام فیلم را وارد کنید: ")).strip()
        if not input_name:
            print(fa("نام فیلم نمیتواند خالی باشد!"))
            continue
        else:
            break
    while True:
        try:
            input_number = int(input(fa("ظرفیت سالن را وارد کنید: ")))
            if input_number <= 0:
                print(fa("ظرفیت معتبر وارد کنید!"))
                continue
            break
        except ValueError:
            print(fa("لطفا عدد وارد کنید!"))
            continue
    while True:
        try:
            total_tickets = int(input(fa("لطفا تعداد تیکت های فروخته شده را وارد کنید: ")))
            if total_tickets < 0:
                print(fa("لطفا تعداد معتبر وارد کنید!"))
                continue
            elif total_tickets > input_number:
                print(fa("لطفا تعداد معتبر وارد کنید!"))
                continue
            break
        except ValueError:
            print(fa("لطفا عدد وارد کنید!"))
            continue
    return {input_name: [input_number, total_tickets]}

