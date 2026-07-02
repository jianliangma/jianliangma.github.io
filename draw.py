from PIL import Image, ImageSequence

# ====== 输入输出路径 ======
input_gif = "track.gif"          # 你的原始 GIF
output_gif = "track1.gif"  # 输出 GIF

# ====== 要保留的区域（左，上，右，下）======
# 这是按你这张图大概写的，后面你可以自己微调
keep_boxes = [
    (18, 20, 201, 110),   # 左上
    (214, 20, 397, 110),  # 右上
    (18, 126, 201, 216),  # 左下
    (214, 126, 397, 216), # 右下
]

# 如果你还想保留右下角的 “Speed × 1.7”
text_box = (292, 205, 420, 238)

# 是否保留文字
keep_text = False

# ====== 处理 GIF ======
img = Image.open(input_gif)

frames = []
durations = []

for frame in ImageSequence.Iterator(img):
    frame = frame.convert("RGBA")
    w, h = frame.size

    # 新建白色背景
    white_bg = Image.new("RGBA", (w, h), (255, 255, 255, 255))

    # 把四个子图贴回去
    for box in keep_boxes:
        crop = frame.crop(box)
        white_bg.paste(crop, box)

    # 可选：保留右下角速度文字
    if keep_text:
        crop_text = frame.crop(text_box)
        white_bg.paste(crop_text, text_box)

    frames.append(white_bg.convert("P", palette=Image.ADAPTIVE))
    durations.append(frame.info.get("duration", img.info.get("duration", 100)))

# 保存为 GIF
frames[0].save(
    output_gif,
    save_all=True,
    append_images=frames[1:],
    loop=img.info.get("loop", 0),
    duration=durations,
    disposal=2
)

print(f"处理完成，已保存到: {output_gif}")