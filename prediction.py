import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
import os
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import tensorflow as tf
tf.get_logger().setLevel('ERROR')
import absl.logging
absl.logging.set_verbosity('error')
import cv2
import numpy as np
import keras
from keras.src.saving.saving_api import load_model

class Prediction:
    def __init__(self):
        self.model_path = os.path.join('model', 'human_bear_wolf_gryf_model.h5')
        self.class_names = ['Bear', 'Gryf', 'Human', 'Wolf']
        self.model = load_model(self.model_path)

    def predict(self, img_path):
        # Wczytanie obrazu
        img = cv2.imread(img_path)
        if img is None:
            raise FileNotFoundError(f"No such file or directory: '{img_path}'")
        
        # Zmiana rozmiaru obrazu
        resize = cv2.resize(img, (256, 256))
        
        # Przygotowanie obrazu do predykcji
        resize = np.expand_dims(resize / 255.0, 0)
        
        # Dokonanie predykcji
        yhat = self.model.predict(resize)
        predicted_class = np.argmax(yhat, axis=1)[0]
        
        # Zwrócenie wyniku
        return self.class_names[predicted_class]
