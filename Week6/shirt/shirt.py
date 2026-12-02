import sys
import pillow
files = ["jpeg","jpg", "png"]
from PIL import Image

if len(sys.argv) != 3 or sys.argv[1].split(".")[1] not in files or sys.argv[2].split(".")[1] not in files or FileNotFoundError or sys.argv[1].split(".")[1] != sys.argv[2].split(".")[1]:
    sys.exit("wrong argument")

image = Image.open(sys.argv[1])
image = ImageOps.fit(image)

shirt = .open(shirt.png)
