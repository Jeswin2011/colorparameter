import cv2
import numpy as np

cap = cv2.VideoCapture(1)

red_intensity = 50
green_intensity = 50
blue_intensity = 50
filter_color = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if filter_color == 'r':
        frame[:, :, 2] = np.clip(frame[:, :, 2] + red_intensity, 0, 255)
    elif filter_color == 'g':
        frame[:, :, 1] = np.clip(frame[:, :, 1] + green_intensity, 0, 255)
    elif filter_color == 'b':
        frame[:, :, 0] = np.clip(frame[:, :, 0] + blue_intensity, 0, 255)

    cv2.imshow("Interactive Filters", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        filter_color = 'r'
    elif key == ord('g'):
        filter_color = 'g'
    elif key == ord('b'):
        filter_color = 'b'
    elif key == ord('i'):
        red_intensity += 10
    elif key == ord('d'):
        blue_intensity -= 10
    elif key == 82:
        green_intensity += 10
    elif key == 84:
        red_intensity -= 10
    elif key == ord('s'):
        filename = input("Enter filename (without extension): ").strip().replace(" ", "_")
        cv2.imwrite(f'{filename}.jpg', frame)
        print(f"Image saved as {filename}.jpg")
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
