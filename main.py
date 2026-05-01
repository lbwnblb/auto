from time import sleep

import pyautogui
from PIL import Image, ImageDraw

prefix = "imag/"
img = Image.open(f"{prefix}/a62cd5d6-3387-4064-8cee-828a33dd380b.png")
W, H = img.size  # 取图片真实宽高
draw = ImageDraw.Draw(img)

# 模型输出的归一化坐标(0~999)
bbox_norm = [692,186,757,233]

# 还原成像素坐标:除以 1000 再乘以真实宽高
bbox = [
    bbox_norm[0] / 1000 * W,
    bbox_norm[1] / 1000 * H,
    bbox_norm[2] / 1000 * W,
    bbox_norm[3] / 1000 * H,
]
cx = (bbox[0] + bbox[2]) / 2
cy = (bbox[1] + bbox[3]) / 2
sleep(3)
pyautogui.click(cx, cy, duration=0.3)

# draw.rectangle(bbox, outline="red", width=3)
# draw.text((bbox[0], bbox[1] - 20), "fire", fill="red")
# img.save(f"{prefix}output.png")