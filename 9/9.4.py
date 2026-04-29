from PIL import Image
from PIL import ImageFont, ImageDraw
img = Image.open('pic.jpg')
imgdrow = ImageDraw.Draw(img)
font = ImageFont.truetype("arial.ttf", 15)
imgdrow.text((10, 10), "hello", font=font)
img.save('imagefont.jpg')