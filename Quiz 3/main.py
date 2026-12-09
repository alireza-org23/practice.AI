import defs as D

list1 = []


def Report():
    sum_rep = []
    number_s = 0
    total = 0
    if not list1:
        print(D.fa("هنوز گزارشی ثبت نشده!"))
        return
    for item in list1:
        for name, number in item.items():
            ave = (number[1] / number[0]) * 100
            total += number[1]
            if ave >= 75:
                number_s += 1
            sum_rep.append(D.fa(f"""اسم کاراگاه: {name}
            تعداد حاضر ها: {number[1]}
            درصد حضور: {int(ave)}%"""))
    print("\n".join(sum_rep))
    print(D.fa(f"""مجموع حاضر ها: {total}
    تعداد جلسات با حداقل %75 درصد: {number_s}"""))




while True:
    D.menu()
    try:
        select = int(input(D.fa("از منو انتخواب کنید: ")))
    except ValueError:
        print(D.fa("لطفا مقدار معتبر وارد کنید!"))
        continue
    if select in (1, 2, 3):
        if select == 1:
            print(D.fa("به بخش ثبت نام خوش امدید."))
            rep = D.Record_Session()
            list1.append(rep)
            print(D.fa("ثبت شد."))
        elif select == 2:
            print(D.fa("به بخش گزارش خوش آمدید."))
            Report()
        else:
            print(D.fa("خدانگهدار..."))
            break
    else:
        print(D.fa("لطفا از منو انتخواب کنید!"))
        continue