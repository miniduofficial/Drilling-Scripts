import random

FILES = "abcdefgh"
RANKS = "12345678"


def get_random_square() -> str:
    file_char = random.choice(FILES)
    rank_char = random.choice(RANKS)
    return file_char + rank_char


def square_colour(square: str) -> str:
    """
    Returns:
        'B' for black
        'W' for white
    Rule:
        a1 is black.
        If file number + rank number is even -> black
        If odd -> white
    """
    file_number = FILES.index(square[0]) + 1
    rank_number = int(square[1])

    if (file_number + rank_number) % 2 == 0:
        return "B"
    return "W"


def ask_try_again() -> bool:
    while True:
        choice = input("Try again? (Y/N): ").strip().upper()
        if choice in ("Y", "N"):
            return choice == "Y"
        print("Please enter Y or N.")


def main():
    print("Square Colour Trainer")
    print("Enter B for Black or W for White.\n")

    while True:
        square = get_random_square()
        answer = square_colour(square)

        while True:
            user_input = input(f"What colour is {square}? (B/W): ").strip().upper()
            if user_input in ("B", "W"):
                break
            print("Please enter only B or W.")

        if user_input == answer:
            print("Correct!")
        else:
            full_answer = "Black" if answer == "B" else "White"
            print(f"Wrong. The correct answer is {full_answer}.")

        print()

        if not ask_try_again():
            print("Goodbye.")
            break

        print()


if __name__ == "__main__":
    main()