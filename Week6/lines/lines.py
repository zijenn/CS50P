import sys

while True:
    try:
        if len(sys.argv) != 2 or sys.argv[1].split(".")[1] != "py":
            sys.exit("error")

        with open(f"{sys.argv[1]}") as file:
            number_of_lines = 0
            for line in (file):
                if line.isspace() == False and line.lstrip().startswith("#") == False:
                    number_of_lines += 1

        print(f"{number_of_lines}")
        break


    except FileNotFoundError:
        sys.exit("error")