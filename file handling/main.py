# with open("note.txt", "r", encoding="utf-8") as file:
#     text = file.read()
# print(text)
# --------------------------------------------
# with open("practice.txt", "w", encoding="utf-8") as file:
#     file.write("سلام از پایتون\n")
# -----------------------------------------
# with open("practice.txt", "a", encoding="utf-8") as file:
#     file.write("سلام از پایتون\n")
# ----------------------------------------------

# x = input("give me note: ")
# with open("journal.txt", "a", encoding="utf-8") as note:
#     note.write(f"{x}\n")
# with open("journal.txt", "r", encoding="utf-8") as reading:
#     text = reading.read()
# print(text)
# --------------------------------------------
# x = []
# while len(x) < 3:
#     try:
#         input_number = int(input("give me number: "))
#     except ValueError:
#         print("pls give me real number!")
#         continue
#     x.append(input_number)
# x = sum(x)
# x = str(x)
# with open("sales_report.txt", "w", encoding="utf-8") as file:
#     file.write(x)
# with open("sales_report.txt", "r", encoding="utf-8") as note:
#     text = note.read()
# print(text)