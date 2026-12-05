import arabic_reshaper
from bidi.algorithm import get_display
from datetime import datetime


class Player:
    def __init__(self, name):
        self.name = name
        self.score = 0

def fa(text):
    display_text = get_display(arabic_reshaper.reshape(text))
    return display_text


def meno():
    print(fa("1) شروع مسابقه"))
    print(fa("2) دیدن گزارش"))
    print(fa("3) خروج"))

def soal():
    soal_1 = {
                "دانشگاه":{
                "esm ostad?": "behnam",
                "esm daneshgah?": "azad",
                "esm TA?": "ali",
                "esm modir goroh?": "sharif",
                "esm project?": "porsesh o pasokh"
                }
                ,
                
                "ریاضی":
                {
                    "7 * 8 = ?": "56",
                    "90 / 2 = ?": "45",
                    "مثلث چند ضلع دارد؟ ": "3",
                    "100 - 37 = ? ": "63",
                    "81 / 9 = ?": "9"
                }
                }
                
    return soal_1


def start_time():
    return datetime.now().strftime("%H:%M")

def finish_time():
    return datetime.now().strftime("%H:%M")