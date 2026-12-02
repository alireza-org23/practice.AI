import Def
import random

while True:
    Def.meno()
    input_meno = input("گزینه مناسب را انتخواب کنید: ").strip()
    
    if input_meno == "1":
        print("شروع مسابقه")
        bank = Def.soal()
        for item in bank:
            print(item)
        while True:
            input_name = input("اسم دسته را وارد کنید: ").strip()
            if input_name in bank:
                print(len(bank[input_name]))
                break
            else:
                print("ورودی معتبر وارد کنید.")
        while True:
            input_number = input("تعداد سوال را وارد کنید: ").strip()
            if input_number in ("2", "3", "4", "5"):
                input_number = int(input_number)
                print(f"تعداد سوال های انتخواب شده {input_number} است.")
                break
            else:
                print("ورودی صحیح وارد کنید.")
        bank_1 = list(bank[input_name])
        random.shuffle(bank_1)
        print(bank_1[:])
    elif input_meno == "2":
        print("نمایش گزارش")
    elif input_meno == "3":
        break
    else:
        print("ورودی نا معتبر!")