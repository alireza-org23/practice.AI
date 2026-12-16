# square = lambda number: number * number

# print(square(5))
# ---------------------------------
# report = [("Linux", 50), ("Python", 30), ("Git", 15)]

# print(sorted(report, key=lambda book: book[1]))
# -------------------------------------------
# report = [("Linux", 50), ("Python", 30), ("Git", 15)]

# print(sorted(report, key=lambda name: len(name[0])))
# -----------------------------------------------
# orders = [("A", 30, 42), ("B", 25, 20), ("C", 40, 49)]

# report = sorted(orders, key=lambda item: abs(item[2] - item[1]))
# print(report)
# ----------------------------
# products = [
#     ("Mouse", 900, 300),
#     ("Keyboard", 1200, 100),
#     ("Headset", 1500, 1000),
# ]
# report = sorted(products, key=lambda sorte: sorte[1] - sorte[2])
# print(report)