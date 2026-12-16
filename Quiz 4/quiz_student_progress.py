import arabic_reshaper
from bidi.algorithm import get_display


def fa(text):
    display_text = get_display(arabic_reshaper.reshape(text))
    return display_text


students = [
    ("مینا", 11, 18),
    ("رضا", 14, 17),
    ("سارا", 15, 13),
    ("علی", 10, 15),
]
while True:
    try:
        x = int(input(fa("حداقل چند نمره بیشتر؟")))
        if x < 0:
            raise ValueError
        else:
            break
    except ValueError:
        print(fa("لطفا عدد معتبر وارد کنید!"))
        continue
list1 = [(item[0], item[2] - item[1]) for item in students if item[2] - item[1] >= x]
report = sorted(list1, key=lambda score: score[1])
if not report:
    print(fa("کسی پیشرفتی نداشت!"))
else:
    print(report)