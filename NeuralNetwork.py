import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import tensorflow as tf
import cv2
from matplotlib import pyplot as plt
import numpy as np
from tensorflow.keras.models import load_model

# Load the model
model = load_model(os.path.join('model', 'human_or_bear_model.h5'))

# Load and preprocess the image
img = cv2.imread("NN_test/bear1.png")
resize = tf.image.resize(img, (256, 256))
plt.imshow(resize.numpy().astype(int))

# Predict and print the class
yhat = model.predict(np.expand_dims(resize / 255.0, 0))
if yhat > 0.5: 
    print('Predicted class is Human')
else:
    print('Predicted class is a Bear')
