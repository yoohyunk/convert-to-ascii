import os
import tempfile

from PIL import Image
import cv2


ASCII_CHARS = "@%#*+=-:. "

def resize_image(image, new_width=100):
    w, h = image.size
    aspect_ratio = h / w
    new_height = int(aspect_ratio * new_width * 0.55)
    return image.resize((new_width, new_height))

def grayscale(image):
    return image.convert("L")

def map_pixels_to_ascii(image):
    pixels = image.getdata()
    chars = []
    for pixel in pixels:
        idx = int(pixel / 255 * (len(ASCII_CHARS) - 1))
        chars.append(ASCII_CHARS[idx])
    return "".join(chars)


def image_to_ascii_filelike(file_obj, new_width=100):
    img = Image.open(file_obj)
    img = resize_image(img, new_width)
    img = grayscale(img)

    ascii_str = map_pixels_to_ascii(img)
    pixel_count = len(ascii_str)

    ascii_img = "\n".join(
        ascii_str[i : i + img.width] for i in range(0, pixel_count, img.width)
    )
    return ascii_img

