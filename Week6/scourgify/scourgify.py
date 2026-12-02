import sys
import csv

if len(sys.argv) != 3:
    sys.exit("wrong argument")

with open (f"{sys.argv[1]}") as file:
    reader = csv.DictReader(file)

    with open (f"{sys.argv[2]}", "w") as file:
        writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
        writer.writeheader()
        for row in reader:
            writer.writerow({"first": row['name'].split(",")[1].lstrip(), "last": row['name'].split(",")[0], "house": row['house']})

