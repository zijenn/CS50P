from datetime import date
import inflect
import sys

p = inflect.engine()



def main():
    print(convert(input("Enter your date of birth: ")))

def convert(d):
    try:
        d = date.fromisoformat(d)
    except ValueError:
        sys.exit("wrong format")

    today = date.today()
    if today >= d:
        diff = today - d
        minutes = int(diff.total_seconds() / 60)
        mins = p.number_to_words(minutes)
        mins = mins.replace("and ", "")
        return(f"{mins} minutes".capitalize())
    else:
        sys.exit("Invalid date.")


if __name__ == "__main__":
    main()