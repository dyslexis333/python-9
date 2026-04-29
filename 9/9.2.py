from PIL import Image
image = Image.open('pic.jpg')
image.show()
res = image.reduce(3)
res.save('pic2.jpg')
res2 = image.transpose(Image.FLIP_LEFT_RIGHT)
res2.save('pic3.jpg')
res3 = image.transpose(Image.FLIP_TOP_BOTTOM)
res3.save('pic4.jpg')