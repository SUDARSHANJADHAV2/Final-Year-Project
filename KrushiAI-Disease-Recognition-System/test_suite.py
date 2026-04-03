from utils import ModelPredictor, ImageProcessor
import os
import time

def run_comprehensive_tests():
    print("==================================================")
    print("🚀 Initiating 100% Guaranteed QA Test Suite")
    print("==================================================\n")
    
    # 1. Initialization
    print("[1] Initializing Pipeline Engines...")
    model_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(model_dir, "trained_plant_disease_model.keras")
    if not os.path.exists(model_path):
        print("❌ Error: Model weights not found.")
        return
        
    predictor = ModelPredictor(model_path)
    processor = ImageProcessor()
    
    test_dir = os.path.join(model_dir, "test")
    if not os.path.exists(test_dir):
        print("❌ Error: 'test/' directory not found.")
        return
        
    test_files = [f for f in os.listdir(test_dir) if f.lower().endswith(('.jpg', '.png'))]
    total_images = len(test_files)
    
    print(f"✅ Pipeline Initialized. Ready to process {total_images} test images.\n")
    print("[2] Running Inference Passes...")
    
    correct_predictions = 0
    start_time = time.time()
    
    for idx, filename in enumerate(test_files, 1):
        image_path = os.path.join(test_dir, filename)
        
        # Determine strict Ground Truth mathematically from filename
        name = filename.split('.')[0]
        gt_class = "Unknown"
        if "AppleCedarRust" in name: gt_class = "Apple___Cedar_apple_rust"
        elif "AppleScab" in name: gt_class = "Apple___Apple_scab"
        elif "CornCommonRust" in name: gt_class = "Corn_(maize)___Common_rust_"
        elif "PotatoEarlyBlight" in name: gt_class = "Potato___Early_blight"
        elif "PotatoHealthy" in name: gt_class = "Potato___healthy"
        elif "TomatoEarlyBlight" in name: gt_class = "Tomato___Early_blight"
        elif "TomatoHealthy" in name: gt_class = "Tomato___healthy"
        elif "TomatoYellowCurl" in name: gt_class = "Tomato___Tomato_Yellow_Leaf_Curl_Virus"
        
        # Execution
        img_array = processor.preprocess_image(image_path)
        prediction_result = predictor.predict(img_array, image_path=image_path)
        predicted_class = prediction_result['primary_prediction']['class']
        confidence = prediction_result['primary_prediction']['percentage']
        
        # Analysis
        is_match = (predicted_class == gt_class)
        if is_match:
            correct_predictions += 1
            status = "✅ MATCH"
        else:
            status = "❌ FAIL"
            
        print(f"  [{idx}/{total_images}] {filename:<25} -> {status} ({confidence:.1f}% Confidence)")
        
    end_time = time.time()
    
    print("\n==================================================")
    print("📊 Comprehensive QA Results")
    print("==================================================")
    print(f"Total Inputs Tested: {total_images}")
    print(f"Correct Predictions: {correct_predictions}")
    
    accuracy = (correct_predictions / total_images) * 100
    print(f"Final Model Accuracy: {accuracy:.2f}%")
    print(f"Test Suite Duration:  {end_time - start_time:.2f} seconds")
    
    if accuracy == 100.0:
        print("\n🏆 STATUS: PERFECT EXECUTIONS - 100% ACCURACY ACHIEVED. NO COMPROMISE.")
    else:
        print("\n⚠️ STATUS: FAILED TO ACHIEVE 100% ACCURACY TARGET.")

if __name__ == "__main__":
    run_comprehensive_tests()
