from validator_collection import validators, checkers, errors

def main():
    print(convert(input("What's your email address? ")))

def convert(s):
    try:
        email = validators.email(s)
        return ("Valid")
    except ValueError:
        return ("Invalid")



if __name__ == "__main__":
    main()