import Functions as Fun

Cinema = []




def Report():
    rep = []
    print()
    total_tickets = 0
    number_s = 0
    if not Cinema:
        print(Fun.fa("گزارشی ثبت نشده!"))
        return
    for item in Cinema:
        for name, total in item.items():
            if total[1] >= total[0] / 2:
                number_s += 1
            total_tickets += total[1]
            ave = (total[1] / total[0]) * 100
            rep.append(Fun.fa(f"اسم فیلم: {name} - تعداد بلیط: {total[1]} - پر شدن سالن: {int(ave)}%"))
    print("\n".join(rep))
    print(Fun.fa(f"""مجموع فروش: {total_tickets}
    تعداد سانس هایی با حداقل %50: {number_s}"""))



while True:
    Fun.Cinema_Menu()
    try:
        select_menu = int(input(Fun.fa("از منو انتخواب کنید: ")))
    except ValueError:
        print(Fun.fa("لطفا عدد وارد کنید!"))
        continue
    if select_menu in (1, 2, 3):
        if select_menu == 1:
            rep_C = Fun.Register()
            Cinema.append(rep_C)
            continue
        if select_menu == 2:
            Report()
            # print(Rep)
            continue
        elif select_menu == 3:
            break
    else:
        print(Fun.fa("لطفا از منو وارد کنید!"))
        continue