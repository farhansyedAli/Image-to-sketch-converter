import numpy as np
import imageio
import scipy.ndimage
import cv2
from tkinter import filedialog


def dodge(front, back):
    fs = front * 255 / (255 - back)
    fs[fs > 255] = 255
    fs[back == 255] = 255
    return fs.astype('uint8')


file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")])

if file_path:
    s = imageio.v2.imread(file_path)
    g = np.dot(s[..., :3], [0.2989, 0.5870, 0.1140])
    i = 255 - g
    blur = scipy.ndimage.gaussian_filter(i, sigma=15)
    r = dodge(blur, g)

    cv2.imwrite("Converted.png", r)

else:
    raise Exception("Error 404!\nImage not Found")
