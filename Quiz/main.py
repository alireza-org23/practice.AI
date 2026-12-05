import Def
import random


reports = []

while True:
    Def.meno()
    input_meno = input(Def.fa("گزینه مناسب را انتخواب کنید: ")).strip()
    
    if input_meno == "1":
        print(Def.fa("شروع مسابقه"))
        start = Def.start_time()
        player_count = 2
        players = []
        for item in range(player_count):
            
            while True:
                name_player = input(Def.fa("اسم خود را وارد کنید: ")).strip()
                
                if name_player == "":
                    print(Def.fa("ورودی معتبر وارد کنید."))
                    continue
                else:
                    break
            player = Def.Player(name_player)
            players.append(player)
        print(len(players))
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
                if input_number > len(bank[input_name]):
                    print(Def.fa(f"""لطفا تعداد معتبر وارد کنید!
                                حداکثر تعداد سوال: {len(bank[input_name])}"""))
                    continue
                print(Def.fa(f"تعداد سوال های انتخواب شده {input_number} است."))
                break
            else:
                print(Def.fa("ورودی صحیح وارد کنید."))
        bank_1 = list(bank[input_name])
        random.shuffle(bank_1)
        selected_questions = bank_1[:input_number]
        
        for player in players:
            print(Def.fa(f"خب الان نوبت {player.name} هستش جواب بده!"))
            for item in selected_questions:
                Answer = input(Def.fa(item) + " ").strip().casefold()
                if Answer == bank[input_name][item].casefold():
                    print(Def.fa("درست"))
                    player.score += 1
                else:
                    print(Def.fa("غلط!"))
            print(Def.fa(f"امتیاز {player.name} {player.score} از {input_number}"))
            Result = (player.score / input_number) * 100
            
            if Result >= 70:
                print(Def.fa("قبول"))
            else:
                print(Def.fa("مردود!"))
        if players[0].score > players[1].score:
            print(Def.fa(f"برنده نهایی: {players[0].name}"))
        elif players[1].score > players[0].score:
            print(Def.fa(f"برنده نهایی: {players[1].name}"))
        elif players[0].score == players[1].score:
            print(Def.fa(f"مساوی"))
        finish = Def.finish_time()
        print(Def.fa(f"""زمان شروع مسابقه: {start}
                    زمان پایان مسابقه: {finish}"""))
        report = {
                "player1": {"name": players[0].name, "score": players[0].score},
                "player2": {"name": players[1].name, "score": players[1].score},
                "start_game" : start,
                "finish_game": finish
                }
        reports.append(report)
        
    elif input_meno == "2":
        if not reports:
            print(Def.fa("هنوز گزارشی ثبت نشده!"))
            continue
        print(Def.fa("نمایش گزارش"))
        for report in reports:
            print(Def.fa(f"""
                        نام بازیکن اول : {report["player1"]["name"]}
                        امتیاز بازیکن اول: {report["player1"]["score"]}
                        نام بازیکن دوم : {report["player2"]["name"]}
                        امتیاز بازیکن دوم: {report["player2"]["score"]}
                        زمان شروع بازی: {report["start_game"]}
                        زمان پایان بازی: {report["finish_game"]}
                        """))
    elif input_meno == "3":
        break
    else:
        print(Def.fa("ورودی نا معتبر!"))
        