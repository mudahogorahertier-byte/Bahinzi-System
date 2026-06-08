import os
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Gutunganya amafoto (Rescaling no guhindura ingano)
datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

# Guhamagara amafoto ari mu bubiko bwa 'dataset'
train_generator = datagen.flow_from_directory(
    'dataset',
    target_size=(150, 150),
    batch_size=16,
    class_mode='binary',
    subset='training'
)

validation_generator = datagen.flow_from_directory(
    'dataset',
    target_size=(150, 150),
    batch_size=16,
    class_mode='binary',
    subset='validation'
)

# 2. Gukora inzego z'ubwenge (Model Architecture)
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
    MaxPooling2D(2, 2),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Flatten(),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid') # 0 = Bizima, 1 = Birwaye
])

# 3. Kwigisha ubwenge bwacu
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

print("Ubwenge buri kwiga (Training)... Tegereza gato...")
model.fit(train_generator, epochs=5, validation_data=validation_generator)

# Kubika ubwenge bwakozwe mu idosiye
model.save('indwara_model_intel.h5')
print("Byarangiye! Ubwenge bwahifshwe nka 'indwara_model_intel.h5'")
