import tensorflow_hub as hub
import tensorflow as tf
import matplotlib.pyplot as plt
import numpy as np

# Task 3: Neural Style Transfer
# Applying artistic styles to photographs.

def load_img(path_to_img):
    img = tf.io.read_file(path_to_img)
    img = tf.image.decode_image(img, channels=3)
    img = tf.image.convert_image_dtype(img, tf.float32)
    img = img[tf.newaxis, :]
    return img

def apply_style(content_path, style_path):
    content_image = load_img(content_path)
    style_image = load_img(style_path)
    
    # Load the Neural Style Transfer model from TF-Hub
    hub_model = hub.load('https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2')
    stylized_image = hub_model(tf.constant(content_image), tf.constant(style_image))
    
    return stylized_image
