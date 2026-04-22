def pi_test():
    user_input = input("To how many places can you recall pi? :")
    digits = list(user_input)

    pi = ["3", ".", 
      "1", "4", "1", "5", "9", "2", "6", "5", "3", "5", "8", "9", "7", "9", "3", "2", "3", "8", 
      "4", "6", "2", "6", "4", "3", "3", "8", "3", "2", "7", "9", "5", "0", "2", "8", "8", "4", 
      "1", "9", "7", "1", "6", "9", "3", "9", "9", "3", "7", "5", "1", "0", "5", "8", "2", "0", 
      "9", "7", "4", "9", "4", "4", "5", "9", "2", "3", "0", "7", "8", "1", "6", "4", "0", "6", 
      "2", "8", "6", "2", "0", "8", "9", "9"]

    matched_values=-2

    for i in range(len(digits)):
        if i >= len(pi):  # Avoid index out of range
            break
        if digits[i] == pi[i]:
            matched_values += 1
        else:
            break  

    print(f"You got pi correct to {matched_values} decimal places!!!")

    x = input("Want to try again? (yes/no): ")
    if x in ("yes", "YES", "Yes", "yeah", "Yeah", "Yup", "yup"):
        pi_test()
    else:
        return

pi_test()