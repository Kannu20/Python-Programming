import random

# valid options
OPTIONS = ["snake", "water", "gun"]


def check_winner(user_choice, comp_choice):
    """
    Returns:
        "user"  -> if user wins
        "comp"  -> if computer wins
        "draw"  -> if both choose same
    """
    if user_choice == comp_choice:
        return "draw"

    # all winning conditions for user
    if (
        (user_choice == "gun" and comp_choice == "snake") or
        (user_choice == "water" and comp_choice == "gun") or
        (user_choice == "snake" and comp_choice == "water")
    ):
        return "user"
    else:
        return "comp"


def main():
    print("Welcome to Snake–Water–Gun Game!")
    print("Rules: gun > snake, water > gun, snake > water\n")

    user_choice = input("Enter your choice (snake / water / gun): ").strip().lower()

    # input validation
    if user_choice not in OPTIONS:
        print("Invalid choice! Please run again and choose snake, water or gun.")
        return

    comp_choice = random.choice(OPTIONS)
    print(f"Computer chose: {comp_choice}")

    result = check_winner(user_choice, comp_choice)

    if result == "draw":
        print("Match Draw!")
    elif result == "user":
        print("You Win! 🎉")
    else:
        print("Computer Wins! 😈")


if __name__ == "__main__":
    main()