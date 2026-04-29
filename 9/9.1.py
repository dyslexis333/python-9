from PIL import Image
image = Image.open('pic.jpg')
image.show()
print("Размер:", image.size)
print("Формат:", image.format)
print("Цветовая модель:", image.mode)