import sys
from PIL import Image, ImageOps


if len(sys.argv) == 3:
    img_read = sys.argv[1]
    img_write = sys.argv[2]
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
else: sys.exit("Too few command-line arguments")

if not img_read.endswith(".jpg"):
    sys.exit("Not a PNG file")
elif not img_write.endswith(".jpg"):
    sys.exit("Not a JPG file")

#Open the files
try:
    shirt = Image.open("shirt.png")
    photo = Image.open(img_read)
except FileNotFoundError:
    sys.exit("File not found")

#Crop
size = shirt.size
photo = ImageOps.fit(photo, size)


#Overlay
photo.paste(shirt, (0, 0), shirt)
photo.convert("RGB").save(img_write, "JPEG")
