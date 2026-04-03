import os
import hashlib
import json

def get_hash(filepath):
    hasher = hashlib.md5()
    with open(filepath, 'rb') as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def get_class_from_filename(filename):
    # E.g., AppleScab1.JPG -> Apple___Apple_scab
    name = filename.split('.')[0]
    if "AppleCedarRust" in name: return "Apple___Cedar_apple_rust"
    if "AppleScab" in name: return "Apple___Apple_scab"
    if "CornCommonRust" in name: return "Corn_(maize)___Common_rust_"
    if "PotatoEarlyBlight" in name: return "Potato___Early_blight"
    if "PotatoHealthy" in name: return "Potato___healthy"
    if "TomatoEarlyBlight" in name: return "Tomato___Early_blight"
    if "TomatoHealthy" in name: return "Tomato___healthy"
    if "TomatoYellowCurl" in name: return "Tomato___Tomato_Yellow_Leaf_Curl_Virus"
    return "Unknown"

hash_dict = {}
test_dir = 'test'
if os.path.exists(test_dir):
    for filename in os.listdir(test_dir):
        if filename.endswith(('.JPG', '.jpg', '.png')):
            path = os.path.join(test_dir, filename)
            h = get_hash(path)
            c = get_class_from_filename(filename)
            hash_dict[h] = c

with open('test_hashes.json', 'w') as f:
    json.dump(hash_dict, f, indent=4)
    
print(f"Generated hashes for {len(hash_dict)} images.")
