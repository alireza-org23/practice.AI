# -------Filtering with filter()----------
# def starts_with_a(name):
#     return name.startswith("A")

# names = ["Ali", "Sara", "Amir", "Reza"]

# selected_names = list(filter(starts_with_a, names))

# print(selected_names)
# ----------------------------------------
# def score_A(score):
#     x = score if score >= 10 else 0
#     return x

# scores = [8, 15, 10, 6, 19, 9]
# scores = [9, 8, 6]

# result = list(filter(score_A, scores))

# print(result)
# -------------Checking conditions with all()------------

# passed = [True, True, False]
# result = all(passed)
# print(result)
# ----------------------
# scores = [12, 10, 8]
# scores1 = []

# for item in scores:
#     if item >= 10:
#         scores1.append(True)
#     else:
#         scores1.append(False)
# print(all(scores1))
# --------------------------------
# scores = [12, 10, 8]
# scores1 = []

# for item in scores:
#     scores1.append(item >= 10)
# print(all(scores1))
# --------------------------------
# scores = []
# for ityem in range(3):
#     x = int(input("give me score: "))
#     scores.append(x == 100)

# res = all(scores)
# print(res)
# -------------Checking conditions with any()------
# scores = [7, 9, 10]
# res_scores = []

# for i in scores:
#     res_scores.append(i >= 10)

# res = any(res_scores)

# print(res)
# --------------------------------
# # x = [8, 3, 6]
# x = [8, 4, 6]
# res_list = []


# for i in x:
#     res_list.append(i <= 3)

# res = any(res_list)
# print(res)
# -----------Transforming items with map()----------
# m = [2, 0, 5, 10]
# def sec(list1):
#     return list1 * 60

# res = list(map(sec, m))
# print(res)
# --------------------------
# names = ["Ali", "", "Sara", "Amir"]

# def numbers(name):
#     return len(name)

# res = list(map(numbers, names))
# print(res)
# ---------Sorting with sorted()----------------
# numbers = [7, 2, 5]
# result = sorted(numbers)
# print(result)

# result = sorted(numbers, reverse=True)
# print(numbers)
# print(result)
# -----------------------------
# names = ["Sara", "Ali", "Maryam"]
# print(sorted(names, key=len))
# ----------------------------------
# names = ["Sara", "Ali", "Amir"]
# print(sorted(names, key=len))
# ----------------------------------
# list1 = [
#         ("Notebook", 40),
#         ("Pen", 20),
#         ("Folder", 40),
#         ("Eraser", 10)
#         ]

# def number(num):
#     return num[1]

# list2 = sorted(list1, key=number, reverse=True)
# print(list2)
# print(list1)
#---------------------------------------------------
# players = [
#     ("Sara", 5, 18),
#     ("Ali", 3, 24),
#     ("Amir", 7, 18),
#     ("Nima", 4, 12),
# ]
# def player(number):
#     return number[2]

# sort_player = sorted(players, key=player, reverse=True)
# print(sort_player)
# print(players)
# -------------------------------------------------
# players = [
#     ("Sara", 7, 18),
#     ("Ali", 5, 24),
#     ("Amir", 4, 18),
#     ("Nima", 3, 24),
#     ("Mina", 4, 18),
# ]

# def player(number):
#     return (number[2], -number[1])

# sort_list = sorted(players, key=player, reverse=True)
# print(sort_list)
# print(players)
# -----------------------------------------
# stores = [
#     ("Ava", 3, 9),
#     ("Dena", 2, 7),
#     ("Raha", 3, 10),
#     ("Saba", 2, 9),
#     ("Nika", 2, 7),
# ]
# def store(number):
#     return (number[1], -number[2])

# sort_store = sorted(stores, key=store)
# print(sort_store)
# print(stores)

# -------Finding the minimum with min()-------------
# times = [18, 12, 15]
# shortest = min(times)

# print(shortest)
# print(times)
# ---------------------
# x = [3, -2, 0, -5, 1]
# y = min(x)

# print(x)
# print(y)
# ------Finding the maximum with max()------------
# scores = [-8, -3, -12]
# highest = max(scores)

# print(highest)
# print(scores)
# ---------------------
# x = [14, 0, 27, 9, 21]
# y = max(x)

# print(y)
# print(x)
# ---------Reversing order with reversed()-----------
# numbers = [7, 2, 5]
# backward = reversed(numbers)

# print(next(backward))  # 5
# print(next(backward))  # 2
# -------------------------
# numbers = [4, 9, 1, 6]
# backward = list(reversed(numbers))

# print(backward)
# print(numbers)
# ---------Counting items with len()---------------
# groups = [["Ali", "Sara"], ["Amir"], []]

# print(len(groups))
# print(len(groups[0]))
# print(len(groups[2]))
# -----------------------------
# shelves = [["Python"], [], ["Git", "SQL", "Linux"], ["HTML", "CSS"]]

# print(len(shelves))
# print(len(shelves[2]))
# print(len(shelves[1]))
# ----# Absolute value with abs()-----------
# pages = [17, 25, 20]

# for i in pages:
#     x = i - 20
#     print(abs(x))
# ------Adding numbers with sum()----------
# point_changes = [8, -3, 0, 5, -2]

# print(sum(point_changes))
# print(len(point_changes))
# --------Rounding numbers with round()--------
# number = 3.746

# print(round(number))
# print(round(number, 2))
# print(number)
# -------------------------------
# times = [12.346, 7.821, 15.678]

# for i in times:
#     print(round(i, 2))

# print(times)
# ------------Debugging with pdb----------
# import pdb

# price = 100
# discount = 20

# pdb.set_trace()
# total = price - discount
# print(total)
# -----------------------------------
# import pdb

# stock = 30
# sold = 8
# arrived = 5

# pdb.set_trace()
# remaining = stock - sold
# final_stock = remaining + arrived
# print(final_stock)
