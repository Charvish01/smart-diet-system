import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing import image_dataset_from_directory
import json

# Load dataset
train_ds = image_dataset_from_directory(
    "UECFOOD100",
    image_size=(224, 224),
    batch_size=32
)

# ✅ SAVE CLASS NAMES (ADDED HERE)
class_names = train_ds.class_names

with open("data/class_names.json", "w") as f:
    json.dump(class_names, f)

print("✅ Class names saved!")

# Normalize
train_ds = train_ds.map(lambda x, y: (x/255.0, y))

# Load pretrained model
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224,224,3))
base_model.trainable = False

# Build model
model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(128, activation='relu'),
    layers.Dense(len(class_names), activation='softmax')   # ✅ dynamic classes
])

# Compile
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Train
model.fit(train_ds, epochs=5)

# Save model
model.save("food_model.h5")

print("✅ Model trained successfully!")