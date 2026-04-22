def e_test():
    user_input = input("To how many places can you recall e? :")
    digits = list(user_input)

    e = ["2", ".",
        "7", "1", "8", "2", "8", "1", "8", "2", "8", "4", "5", "9", "0", "4",
        "5", "2", "3", "5", "3", "6", "0", "2", "8", "7", "4", "7", "1", "3",
        "5", "2", "6", "6", "2", "4", "9", "7", "7", "5", "7", "2", "4", "7",
        "0", "9", "3", "6", "9", "9", "9", "5", "9", "5", "7", "4", "9", "6",
        "6", "9", "6", "7", "6", "3"]

    matched_values = -2

    for i in range(len(digits)):
        if i >= len(e):
            break
        if digits[i] == e[i]:
            matched_values += 1
        else:
            break

    print(f"You got e correct to {matched_values} decimal places!!!")

    x = input("Want to try again? (yes/no): ")
    if x.lower() in ("yes", "yeah", "yup"):
        e_test()

e_test()
