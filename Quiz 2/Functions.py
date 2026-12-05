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

