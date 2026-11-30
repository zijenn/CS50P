import random


def main():
    level = int(get_level())
    no_of_questions = 0
    correct_entries = 0
    no_of_errors = 0
    while True:
        X = generate_integer(level)
        Y = generate_integer(level)

        if no_of_questions > 9:
            print(f"Score: {correct_entries}")
            break

        while True:
            try:
                ans = int(input(f"{X} + {Y} = "))
                if ans == X + Y:
                    correct_entries += 1
                    no_of_questions +=1
                    break
                elif ans != X + Y and no_of_errors < 2:
                    print("EEE")
                    no_of_errors += 1
                    continue
                break
            except ValueError:
                break

        


def get_level():
    while True:
        level = input("Level: ")
        if level in ["1", "2", "3"]:
            return level
        else:
            continue


def generate_integer(level):
    X = random.randint(1, 10**level - 1)
    return X


if __name__ == "__main__":
    main()