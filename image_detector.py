from PIL import Image
import numpy as np

def analyze_image(image_path):
    image = Image.open(image_path).convert("RGB")
    image_array = np.array(image)

    variance = np.var(image_array)
    sharpness = np.mean(np.abs(np.diff(image_array.astype(float))))

    score = min(100, round((variance + sharpness) / 1000, 2))

    if score < 30:
        return "Likely AI-Generated Image 🤖", score
    elif score < 60:
        return "Possibly AI-Generated ⚠️", score
    else:
        return "Likely Real Image 📷", score
