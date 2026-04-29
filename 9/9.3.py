from PIL import Image
from PIL import ImageFilter
for i in range(1, 6):
    img = Image.open(str(i) + '.jpg')
    res = img.filter(ImageFilter.SHARPEN)
    res.save('C:/Users/User/Desktop/ㅤ/UNIVERSITY/АИП/Python(1курс 2сем)/practice9-main/Новая папка/' + str(i) + 'sharp.jpg')

