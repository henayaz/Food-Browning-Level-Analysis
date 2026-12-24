from pathlib import Path
import cv2
import numpy as np
import matplotlib.pyplot as plt


def main():
    image_path = Path(__file__).resolve().parents[1] / 'data' / 'samples' / 'food.jpg'
    image = cv2.imread(str(image_path))

    if image is None:
        print('Image not found')
        return

    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    mask = np.zeros(image.shape[:2], dtype=np.uint8)
    height, width = image.shape[:2]

    rect = (int(width * 0.07), int(height * 0.04),
            int(width * 0.67), int(height * 0.90))

    bg_model = np.zeros((1, 65), np.float64)
    fg_model = np.zeros((1, 65), np.float64)

    cv2.grabCut(image, mask, rect, bg_model,
                fg_model, 5, cv2.GC_INIT_WITH_RECT)

    food_mask = (mask == 1) | (mask == 3)

    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    lower_brown = np.array([0, 60, 20])
    upper_brown = np.array([30, 255, 170])

    brown_mask = cv2.inRange(
        hsv_image, lower_brown, upper_brown
    )

    browned = (brown_mask > 0) & food_mask

    food_pixels = np.count_nonzero(food_mask)
    brown_pixels = np.count_nonzero(browned)

    if food_pixels == 0:
        print('No food detected')
        return

    percentage = brown_pixels / food_pixels * 100

    if percentage < 30:
        level = 'Lightly Browned'
    elif percentage < 60:
        level = 'Moderately Browned'
    else:
        level = 'Heavily Browned'

    print(f'Browning Percentage: {percentage:.2f}%')
    print(f'Browning Level: {level}')

    segmented = rgb_image * food_mask[:, :, None]

    result = rgb_image.copy()
    result[browned] = [255, 0, 0]

    plt.figure(figsize=(14, 5))

    plt.subplot(1, 3, 1)
    plt.imshow(rgb_image)
    plt.title('Original Image')
    plt.axis('off')

    plt.subplot(1, 3, 2)
    plt.imshow(segmented)
    plt.title('Segmented Food')
    plt.axis('off')

    plt.subplot(1, 3, 3)
    plt.imshow(result)
    plt.title('Detected Browned Areas')
    plt.axis('off')

    plt.suptitle(f'Browning: {percentage:.2f}% - {level}')
    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    main()