# inference_derma.py (dummy sementara)

import random
from PIL import Image

# Simulasi 7 kelas dari HAM10000
LABELS = [
    "Melanocytic nevi",
    "Melanoma",
    "Benign keratosis",
    "Basal cell carcinoma",
    "Actinic keratoses",
    "Vascular lesions",
    "Dermatofibroma",
]

def predict_image(file):
    # buka gambar biar Streamlit tetap bisa nampilin
    img = Image.open(file).convert("RGB")

    # pilih kelas random & confidence random (buat simulasi)
    class_name = random.choice(LABELS)
    confidence = round(random.uniform(0.6, 0.98), 2)

    return {
        "class_id": LABELS.index(class_name),
        "class_name": class_name,
        "confidence": confidence
    }
