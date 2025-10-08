# src/preprocess.py
import os
import numpy as np
from skimage.io import imread
from skimage.transform import resize

def load_images_from_folder(folder, target_size=(128,128), max_images=None):
    images = []
    filenames = []
    for i, fname in enumerate(os.listdir(folder)):
        if max_images and i>=max_images:
            break
        path = os.path.join(folder, fname)
        try:
            img = imread(path)
            img = resize(img, target_size, anti_aliasing=True)
            if img.shape[-1] == 4:
                img = img[..., :3]
            images.append((img * 255).astype('uint8'))
            filenames.append(fname)
        except Exception as e:
            print("error reading", path, e)
    return images, filenames
