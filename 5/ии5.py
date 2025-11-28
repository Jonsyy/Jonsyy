import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread('NN.jpg', cv2.IMREAD_GRAYSCALE)

if img is None:
    raise ValueError("Файл 'NN.jpg' не найден или не удалось загрузить.")

clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))

clahe_img = clahe.apply(img)

print("STD до CLAHE:", np.std(img))
print("STD после CLAHE:", np.std(clahe_img))

plt.figure(figsize=(12,6))

plt.subplot(2,2,1)
plt.title('Исходное изображение NN.jpg')
plt.imshow(img, cmap='gray')
plt.axis('off')

plt.subplot(2,2,2)
plt.title('Гистограмма исходного')
plt.hist(img.ravel(), bins=256, range=[0,256], color='gray')

plt.subplot(2,2,3)
plt.title('После CLAHE')
plt.imshow(clahe_img, cmap='gray')
plt.axis('off')

plt.subplot(2,2,4)
plt.title('Гистограмма после CLAHE')
plt.hist(clahe_img.ravel(), bins=256, range=[0,256], color='gray')

plt.tight_layout()
plt.show()
