from pathlib import Path
import cv2
import matplotlib.pyplot as plt


def main():
    image_path = Path(__file__).resolve().parents[1] / 'data' / 'samples' / 'food.jpg'
    image = cv2.imread(str(image_path))

    if image is None:
        print('Image not found')
        return

    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)

    plt.figure(figsize=(12, 4))

    plt.subplot(1, 3, 1)
    plt.imshow(rgb_image)
    plt.title('Original Image')
    plt.axis('off')

    plt.subplot(1, 3, 2)
    plt.imshow(gray_image, cmap='gray')
    plt.title('Grayscale')
    plt.axis('off')

    plt.subplot(1, 3, 3)
    plt.imshow(blurred_image, cmap='gray')
    plt.title('Gaussian Blur')
    plt.axis('off')

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    main()