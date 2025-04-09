from PIL import Image,ImageFilter


def main():
    with Image.open("Picture1.png") as img:
        img=img.rotate(80)
        img=img.filter(Imagefilter.BLUR)
        img.save("Pic2.png")


main()
