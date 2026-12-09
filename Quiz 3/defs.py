import arabic_reshaper
from bidi.algorithm import get_display




def fa(text):
    display_text = get_display(arabic_reshaper.reshape(text))
    return display_text


def menu():
    print(fa("1) ثبت جلسه"))
    print(fa("2) گزارش"))
    print(fa("3) خروج"))

def Record_Session():
    name = input(fa("نام کاراگاه را وارد کنید: ")).strip()
    while True:
        try:
            N_registrants = int(input(fa("تعداد ثبت نام شده هارا وارد کنید: ")))
            if N_registrants > 0:
                break
            else:
                print(fa("لطفا عدد مثبت وارد کنید!"))
                continue
        except ValueError:
            print(fa("لطفا عدد وارد کنید!"))
            continue
    while True:
        try:
            N_attendees = int(input(fa("تعداد حاضر هارا وارد کنید: ")))
            if N_attendees >= 0 and N_attendees <= N_registrants:
                break
            else:
                print(fa(f"لطفا عددی بین 0 و {N_registrants} وارد کنید!"))
                continue
        except ValueError:
            print(fa("لطفا عدد وارد کنید!"))
            continue
    return {name: [N_registrants, N_attendees]}