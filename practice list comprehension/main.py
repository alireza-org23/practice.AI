# scores = [12, 15, 18]
# scores_doubles = []

# for score in scores:
#     scores_doubles.append(score * 2)

# print(scores_doubles)
# -----------------------------------
# scores = [12, 15, 18]
# scores_doubles = [score + 1 for score in scores]

# print(scores_doubles)
# -----------------------
# scores = [12, 15, 18]
# scores2 = [score + 1 for score in scores if score >= 15]
# print(scores2)
# -----------------------
# scores = [95, 100, 140, 80]
# scores1 = [score - 20 for score in scores if score >= 100]

# print(scores1)
# -----------------------------
# halls = [
#     ("A", 20, 17),
#     ("B", 15, 14),
#     ("C", 10, 10),
#     ("D", 12, 6),
# ]

# x = [(item[0], item[1] - item[2]) for item in halls if item[1]- item[2] >= 3]
# total = sum(item[1] for item in x)
# # total = sum(total)
# # for item in halls:
# #     num = item[1] - item[2]
# #     if num >= 3:
# #         total += num
# #         x.append((item[0], num))
# # x = [item[1] - item[2] for item in x ]
# print(x)
# print(total)
# -----------------------------------------------
# books = [
#     ("Python", 120, 90),
#     ("Git", 80, 65),
#     ("Linux", 150, 100),
#     ("SQL", 60, 60),
# ]

# report = [(item[0], item[1] - item[2]) for item in books if item[1] - item[2] >= 30]
# total = sum(item[1] for item in report)
# print(report)
# print(total)
# --------------------------------------
# books = [
#     ("Python", 120, 90),
#     ("Git", 80, 65),
#     ("Linux", 150, 100),
#     ("SQL", 60, 60),
# ]

# report = [(item[0], item[1] - item[2]) for item in books if item[1] - item[2] >= 30]
# total = 0
# for item in report:
#     total += item[1]
# print(report)
# print(total)
# --------------------------------
# books = [
#     ("Python", 120, 90),
#     ("Git", 80, 65),
#     ("Linux", 150, 100),
#     ("SQL", 60, 60),
# ]

# report = [(item[0], item[1] - item[2]) for item in books if item[1] - item[2] >= 30]
# total = [item[1] for item in report]
# total = sum(total)
# print(report)
# print(total)
# -------------------------------