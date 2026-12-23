# --------Walrus operator------
# if (length := len("hi")) > 3:
#     print(length)
# print(length)
# ----------------------------------
# while (command := input("give me name: ")) != "exit":
#     print(command)
# print("exit")
# ---------Identity operators-----
# list1 = [10, 20, 30]
# list2 = [10, 20, 30]
# list3 = list1

# print(list1 == list2)
# print(list1 is list2)
# print(list1 is list3)
# print(list1 is not list2)
# print(list1 is not list3)
# -----------Membership operators-----
# numbers = [10, 20, 30]

# print(30 in numbers)  # True
# print(25 in numbers)  # False
# print(30 not in numbers)  # False
# print(25 not in numbers)  # True
# ----------Conditional expression------------
# score = 17
# result = "Pass" if score >= 10 else "Fail"
# print(result)
# ---------------------------------
# input_number = int(input("give me number: "))

# result = "Even" if input_number % 2 == 0 else "Odd"
# print(result)
# ------------------------------------
# x = int(input("give me gheymat: "))

# result = 0 if x >= 500_000 else 30_000  if x >= 200_000 else 50_000
# print(result)
# ---------------------------
# input_number = int(input("give me: "))

# result = "Large" if input_number >= 2000 else "Medium" if input_number >= 500 else "Small"
# print(result)
