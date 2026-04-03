import sys
import json
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from disease_info import DISEASE_INFO

model_classes = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 
    'Cherry_(including_sour)___healthy', 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 
    'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 
    'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 
    'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot',
    'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 
    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 
    'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 
    'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 
    'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 
    'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

missing_from_info = [c for c in model_classes if c not in DISEASE_INFO]
if missing_from_info:
    print(f"Missing from DISEASE_INFO: {missing_from_info}")
else:
    print("All 38 classes are present in DISEASE_INFO.")

# check schema
required_keys = ['name', 'plant', 'scientific_name', 'severity', 'description', 'symptoms', 'causes', 'treatment', 'prevention']
issues = []
for k, v in DISEASE_INFO.items():
    for req in required_keys:
        if req not in v:
            issues.append(f"{k} is missing '{req}'")
        elif not v[req]:
            issues.append(f"{k} has empty '{req}'")

if issues:
    for i in issues:
        print(i)
else:
    print("All classes have perfect schema and no empty values.")
