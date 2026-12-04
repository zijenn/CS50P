import re

def main():
    print(convert(input("Hours: ")))


def convert(s):
    front = r"([1-9][0-2]|[1-9])"
    back = r"([0-5][0-9])"
    if matches:= re.search(rf"^{front}:?{back}? (AM|PM) to {front}:?{back}? (AM|PM)$", s):
        start_hour, start_min, start_part, end_hour, end_min, end_part = matches.groups()

        if start_min is None:
            start_min = 0

        if end_min is None:
            end_min = 0
        start_hour, start_min, end_hour, end_min  = map(int, [start_hour, start_min, end_hour, end_min])

        if start_part == "PM" and start_hour != 12:
            start_hour += 12

        if start_part == "AM" and start_hour == 12:
            start_hour = 0

        if end_part == "PM" and end_hour != 12:
            end_hour += 12

        if end_part == "AM" and end_hour == 12:
            end_hour = 0

        if not 0 <= start_hour <= 23 or not 0 <= end_hour <= 23 or not 0 <= start_min <= 59 or not 0 <= end_min <= 59:
            raise ValueError("wrong format")

        return(f"{start_hour:02}:{start_min:02} to {end_hour:02}:{end_min:02}")
    else:
        raise ValueError("wrong format")



if __name__ == "__main__":
    main()