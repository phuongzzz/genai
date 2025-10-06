from image_utils import load_image, save_image
import cv2

input_path = './images/input/sample_input.jpg'
output_path = './images/output/sample_output.jpg'

image = load_image(input_path)
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
save_image(output_path, gray_image)

