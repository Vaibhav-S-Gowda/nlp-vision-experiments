import numpy as np
from PIL import Image

width, height = 600, 800

img = np.zeros((height, width, 3), dtype=np.uint8)

# Draw Background
img[:] = (35, 29, 43) # Sky color
img[int(height*0.85): height, 0: width] = (35, 55, 43) # Ground

# Draw Building
img[int(height*0.1):int(height*0.9), int(width*0.2):int(width*0.8)] = (94, 101, 107)

# Draw Window
for row in range(6):
    for col in range(5):
        if np.random.randint(0, 8) == 5:
            window_color = (240, 230, 140)
        else:
            window_color = (28, 23, 45)
        img[
            int(height*0.1 + 100*row + 20): int(height* 0.1 + 100*row + 60 + 20),
            int(width*0.2 + 75*col + 15): int(width * 0.2 + 75*col + 30 + 15)
        ] = window_color

# Save Image
Image.fromarray(img).save("officeBuilding.png")