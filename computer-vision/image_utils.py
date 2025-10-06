import cv2
import os

def load_image(input_path: str):
    image = cv2.imread(input_path)
    if image is None:
        raise FileNotFoundError(f"Không tìm thấy ảnh tại: {input_path}")
    return image

def save_image(output_path: str, image):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, image)
    print(f"✅ Ảnh đã được lưu tại: {output_path}")

