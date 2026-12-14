import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
import subprocess

INPUT_VIDEO = "bad_apple.mp4"

OUTPUT_FOLDER = "output"

OUTPUT_VIDEO = os.path.join(
    OUTPUT_FOLDER,
    "bad_apple_emojis.mp4"
)

TEMP_VIDEO = os.path.join(
    OUTPUT_FOLDER,
    "temp.mp4"
)

COLUMNS = 100
ROWS = 56
SIZE = 24

FONT = r"C:\Windows\Fonts\seguiemj.ttf"

EMOJIS = [
    "🌑",
    "🌒",
    "🌓",
    "🌔",
    "🌕",
    "🌖",
    "🌗",
    "🌘"
]

BACKGROUND = (30, 30, 30)

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

if not os.path.exists(INPUT_VIDEO):
    raise FileNotFoundError("Could not find bad_apple.mp4")

font = ImageFont.truetype(FONT, SIZE)


def create_emoji(emoji):

    image = Image.new(
        "RGB",
        (SIZE, SIZE),
        BACKGROUND
    )

    draw = ImageDraw.Draw(image)

    box = draw.textbbox(
        (0, 0),
        emoji,
        font=font,
        embedded_color=True
    )

    width = box[2] - box[0]
    height = box[3] - box[1]

    x = (SIZE - width) // 2 - box[0]
    y = (SIZE - height) // 2 - box[1]

    draw.text(
        (x, y),
        emoji,
        font=font,
        embedded_color=True
    )

    return np.array(image)


EMOJI_IMAGES = [
    create_emoji(emoji)
    for emoji in EMOJIS
]


def convert_frame(frame):

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    resized = cv2.resize(
        gray,
        (COLUMNS, ROWS),
        interpolation=cv2.INTER_AREA
    )

    result = np.empty(
        (
            ROWS * SIZE,
            COLUMNS * SIZE,
            3
        ),
        dtype=np.uint8
    )

    for y in range(ROWS):

        for x in range(COLUMNS):

            brightness = int(resized[y, x])

            index = min(
                brightness * len(EMOJIS) // 256,
                len(EMOJIS) - 1
            )

            emoji = EMOJI_IMAGES[index]

            start_y = y * SIZE
            start_x = x * SIZE

            result[
                start_y:start_y + SIZE,
                start_x:start_x + SIZE
            ] = emoji

    return result


video = cv2.VideoCapture(INPUT_VIDEO)

if not video.isOpened():
    raise RuntimeError("Could not open the video")

fps = video.get(cv2.CAP_PROP_FPS)

if not fps or fps <= 0:
    fps = 30

total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

WIDTH = COLUMNS * SIZE
HEIGHT = ROWS * SIZE

codec = cv2.VideoWriter_fourcc(*"mp4v")

writer = cv2.VideoWriter(
    TEMP_VIDEO,
    codec,
    fps,
    (WIDTH, HEIGHT)
)

if not writer.isOpened():
    raise RuntimeError("Could not create the video")

print("Starting conversion...")
print(f"FPS: {fps}")
print(f"Frames: {total_frames}")

counter = 0

try:

    while counter < total_frames:

        success, frame = video.read()

        if not success:
            break

        image = convert_frame(frame)

        image = cv2.cvtColor(
            image,
            cv2.COLOR_RGB2BGR
        )

        writer.write(image)

        counter += 1

        if counter % 50 == 0:

            percentage = counter / total_frames * 100

            print(
                f"Progress: {percentage:.1f}% "
                f"({counter}/{total_frames})"
            )

finally:

    video.release()
    writer.release()

print("\nConversion finished.")
print(f"Frames processed: {counter}")

print("\nAdding audio and compressing video...")

subprocess.run([
    "ffmpeg",
    "-y",
    "-i", TEMP_VIDEO,
    "-i", INPUT_VIDEO,
    "-map", "0:v:0",
    "-map", "1:a:0",
    "-c:v", "libx264",
    "-preset", "medium",
    "-crf", "20",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-shortest",
    "-movflags", "+faststart",
    OUTPUT_VIDEO
], check=True)

os.remove(TEMP_VIDEO)

print("\nProcess completed.")
print(f"Output video: {OUTPUT_VIDEO}")
