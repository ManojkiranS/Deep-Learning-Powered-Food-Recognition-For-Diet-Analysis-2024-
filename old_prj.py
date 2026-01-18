Part 1 - Building the CNN
 
# Importing the Keras libraries and packages
from keras.models import Sequential
from keras.layers import Convolution2D
from keras.layers import MaxPooling2D
from keras.layers import Flatten
from keras.layers import Dense
from keras.models import model_from_json
 
batch_size = 32
 
from tensorflow.keras.preprocessing.image import ImageDataGenerator
 
# All images will be rescaled by 1./255
train_datagen = ImageDataGenerator(rescale=1/255)
 
# Flow training images in batches of 128 using train_datagen generator
train_generator = train_datagen.flow_from_directory(
        'dataset',# This is the source directory for training images
        target_size=(200, 200), # All images will be resized to 200 x 200
        batch_size = batch_size,
        # Specify the classes explicitly
        classes = ['briyani','burger','dosa','idly','noodles','pizza','soup'],
        # Since we use categorical_crossentropy loss, we need categorical labels
        class_mode='categorical')
 
import tensorflow as tf
 
model = tf.keras.models.Sequential([
    # Note the input shape is the desired size of the image 200x 200 with 3 bytes color
    # The first convolution
    tf.keras.layers.Conv2D(16, (3,3), activation='relu', input_shape=(200, 200, 3)),
    tf.keras.layers.MaxPooling2D(2, 2),
    # The second convolution
    tf.keras.layers.Conv2D(32, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),
    # The third convolution
    tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),
    # The fourth convolution
    tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),
    # The fifth convolution
    tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),
    # Flatten the results to feed into a dense layer
    tf.keras.layers.Flatten(),
    # 128 neuron in the fully-connected layer
    tf.keras.layers.Dense(128, activation='relu'),
    # 5 output neurons for 5 classes with the softmax activation
    tf.keras.layers.Dense(7, activation='softmax')
])
 
model.summary()
 
from tensorflow.keras.optimizers import RMSprop
 
model.compile(loss='categorical_crossentropy',
              optimizer=RMSprop(learning_rate=0.001),
              metrics=['acc'])
 
total_sample = train_generator.n
 
n_epochs = 30
 
history = model.fit(
        train_generator,
        steps_per_epoch=int(total_sample/batch_size),  
        epochs=n_epochs,
        verbose=1)
 
model.save('model.h5')
 
import numpy as np
from keras.preprocessing import image
test_image = image.load_img('2.jpeg', target_size = (200,200))
#test_image = image.img_to_array(test_image)
test_image = np.expand_dims(test_image, axis=0)
result = model.predict(test_image)
 
if result[0][0] == 1:
    print("BRIYANI")
elif result[0][1] == 1:
    print("BURGER")
elif result[0][2] == 1:
    print("DOSA")
elif result[0][3] == 1:
    print("IDLY")
elif result[0][4] == 1:
    print("NOODLES")
elif result[0][5] == 1:
    print("PIZZA")
elif result[0][6] == 1:
    print("SOUP")
 
PREDICT.PY
import tensorflow as tf
classifierLoad = tf.keras.models.load_model('model.h5') # load the model here
import pandas as pd
import numpy as np
import cv2
from keras.preprocessing import image
test_image1 = cv2.imread('3.jpg',0)
test_image = image.load_img('3.jpg', target_size = (200,200))  # load the sample image here
#test_image = image.img_to_array(test_image)
test_image = np.expand_dims(test_image, axis=0)
result = classifierLoad.predict(test_image)
if result[0][0] == 1:
    print("briyani")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('briyani.xlsx')
    print(df)
elif result[0][1] == 1:
    print("burger")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('burger.xlsx')
    print(df)
elif result[0][2] == 1:
    print("dosa")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('dosa.xlsx')
    print(df)
elif result[0][3] == 1:
    print("idly")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('idly.xlsx')
    print(df)
elif result[0][4] == 1:
    print("noodles")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('noodles.xlsx')
    print(df)
elif result[0][5] == 1:
    print("pizza")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('pizza.xlsx')
    print(df)
elif result[0][6] == 1:
    print("soup")
    test_image1 = cv2.resize(test_image1, (380,360))                
    cv2.imshow('sampleimage',test_image1)
    cv2.waitKey(0)
    df = pd.read_excel('soup.xlsx')
    print(df)
  # this are results
 

