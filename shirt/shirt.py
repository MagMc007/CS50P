import sys
from PIL import Image,ImageOps
import os

def main():
    image_overlay(get_file_name())

def check_file(file_name):
    if not file_name.endswith((".png",".jpeg",".jpg",".PNG",".JPEG",".JPG")):
        sys.exit("Invalid input")
    return True

def splitter(file_name):
    _, ext = os.path.splitext(file_name)
    return ext

def get_file_name():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        elif len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:
            if check_file(sys.argv[1]) and check_file(sys.argv[2]):
                if not splitter(sys.argv[2]) == splitter(sys.argv[1]):
                    sys.exit("Input and output have different extensions")
                return sys.argv[1:]
    except ValueError:
        sys.exit("Invalid input")

def image_overlay(image_names):
    try:
       img_before,image_after=image_names
       img=Image.open(img_before)
       overlay_image=Image.open("shirt.png")
       image_resized=ImageOps.fit(img,overlay_image.size,method=Image.BICUBIC,bleed=0.0,centering=(0.5,0.5))
       image_resized.paste(overlay_image,(0,0),overlay_image)
       image_resized.save(image_after)

    except FileNotFoundError:
        sys.exit("Input file does not exist")
if __name__ == "__main__":
    main()


