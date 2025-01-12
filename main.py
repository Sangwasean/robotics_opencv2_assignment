import cv2

import utils.transport
import utils.session
image = cv2.imread('assignment-001-given.jpg')

x, y, w, h = 260, 190, 727, 730

cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 10)


text = "RAH972U"
font = cv2.FONT_HERSHEY_DUPLEX
font_scale = 3
font_color = (0, 255, 0)
thickness = 6

(text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
offset = 410
text_x = x + (w - text_width) // 2 + offset
text_y = y - 16
background_x1 = text_x - 10
background_y1 = text_y - text_height - 40
background_x2 = text_x + text_width + 10
background_y2 = text_y + 10


overlay = image.copy()
cv2.rectangle(image, (background_x1, background_y1), (background_x2, background_y2), (0, 0, 0), -1)
alpha=0.6
cv2.addWeighted(overlay, alpha, image, 1 - alpha, 0, image)

cv2.putText(image, text, (text_x, text_y), font, font_scale, font_color, thickness)


cv2.imwrite('result.jpg', image)

print("Image processing completed! The result has been saved.")
