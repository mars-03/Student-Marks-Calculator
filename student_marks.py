def get_marks(subject):
    """Prompt until the user enters a valid mark between 0 and 100."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_grade(average):
    """Return the grade based on the average marks."""
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    else:
        return "C"


def main():
    print("=== Student Result Calculator ===\n")

    maths = get_marks("Mathematics")
    python = get_marks("Python")
    chemistry = get_marks("Chemistry")

    total = maths + python + chemistry
    average = total / 3
    grade = calculate_grade(average)

    print("\n=== Result ===")
    print(f"Total Marks   : {total:.2f} / 300")
    print(f"Average Marks : {average:.2f}")
    print(f"Grade         : {grade}")


if __name__ == "__main__":
    main()
