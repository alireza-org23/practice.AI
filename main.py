import Def
import random

while True:
    Def.meno()
    input_meno = input(Def.fa("گزینه مناسب را انتخواب کنید: ")).strip()
    
    if input_meno == "1":
        print(Def.fa("شروع مسابقه"))
        bank = Def.soal()
        for item in bank:
            print(Def.fa(item))
        while True:
            input_name = input(Def.fa("اسم دسته را وارد کنید: ")).strip()
            if input_name in bank:
                print(len(bank[input_name]))
                break
            else:
                print(Def.fa("ورودی معتبر وارد کنید."))
        while True:
            input_number = input(Def.fa("تعداد سوال را وارد کنید: ")).strip()
            if input_number in ("2", "3", "4", "5"):
                input_number = int(input_number)
                print(Def.fa(f"تعداد سوال های انتخواب شده {input_number} است."))
                break
            else:
                print(Def.fa("ورودی صحیح وارد کنید."))
        bank_1 = list(bank[input_name])
        random.shuffle(bank_1)
        selected_questions = bank_1[:input_number]
        
        for item in selected_questions:
            Answer = input(Def.fa(item) + " ").strip()
            if Answer == bank[input_name][item]:
                print(Def.fa("درست"))
            else:
                print(Def.fa("غلط!"))
    elif input_meno == "2":
        print(Def.fa("نمایش گزارش"))
    elif input_meno == "3":
        break
    else:
        print(Def.fa("ورودی نا معتبر!"))
        