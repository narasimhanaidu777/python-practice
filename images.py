from PIL import Image

img = Image.open("car.jpg")
# img.show()

# print(img.format)
# print(img.size)
# print(img.mode)

# resized = img.resize((4000, 2000))
# resized.show()

# cropped = img.crop((1000, 1000, 4000, 4000))
# cropped.show()

rotated = img.rotate(45)
rotated.show()

flipped = img.transpose(Image.FLIP_LEFT_RIGHT)
flipped.show()

img.save("car_edited.jpg")

gray = img.convert("L")
gray.show()

from PIL import ImageDraw

draw = ImageDraw.Draw(img)
draw.text((500, 500), "Hello", fill="white")
img.show()