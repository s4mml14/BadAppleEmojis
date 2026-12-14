# Bad Apple!! — Emoji Animation 🌙

A small project that recreates the **Bad Apple!!** music video using moon phase emojis.

Instead of displaying regular pixels, each frame is converted into a grid of moon emojis. Their brightness creates the shapes and animations of the original video.

## Preview

The animation uses eight moon phases:

| Emoji | Brightness |
|---|---|
| 🌑 | Darkest |
| 🌒 | Very dark |
| 🌓 | Dark |
| 🌔 | Medium dark |
| 🌕 | Brightest |
| 🌖 | Medium bright |
| 🌗 | Light |
| 🌘 | Very light |

## How It Works

The project processes the original video frame by frame:

1. **OpenCV** reads the original video.
2. Each frame is converted to grayscale.
3. The image is resized to a grid of 100 columns and 56 rows.
4. Each pixel is assigned a moon emoji based on its brightness.
5. **Pillow** renders the emojis into individual frames.
6. The frames are combined into a temporary video.
7. **FFmpeg** adds the original audio and compresses the final video.

The result is an animated video made entirely of moon phase emojis, with the original soundtrack.

## Technologies Used

- Python 3
- OpenCV
- NumPy
- Pillow
- FFmpeg

## Requirements

Before running the project, make sure you have:

- Python 3 installed.
- FFmpeg installed and available in your system PATH.
- Windows with the Segoe UI Emoji font (`seguiemj.ttf`).

Install the required Python libraries:

```bash
pip install opencv-python numpy pillow
```

## Project Structure

```text
BadAppleEmojis/
│
├── bad_apple.mp4
├── bad_apple.py
├── README.md
│
└── output/
    └── bad_apple_emojis.mp4
```

- `bad_apple.mp4`: Original video used as input.
- `bad_apple.py`: Main Python script.
- `output/`: Folder where the generated video is saved.
- `bad_apple_emojis.mp4`: Final video with audio and compression.

## How to Run

1. Clone or download this repository.
2. Place the original video named `bad_apple.mp4` in the main project folder.
3. Install the required Python libraries.
4. Make sure FFmpeg is installed and accessible from the terminal.
5. Run the script:

```bash
python bad_apple.py
```

The script automatically processes the video, adds the original soundtrack, compresses the result, and saves the final file inside the `output` folder.

## Configuration

Some visual settings can be changed directly in `bad_apple.py`:

| Variable | Description | Default |
|---|---|---|
| `COLUMNS` | Number of emoji columns | `100` |
| `ROWS` | Number of emoji rows | `56` |
| `SIZE` | Size of each emoji | `24` |
| `FONT` | Emoji font location | Segoe UI Emoji |
| `EMOJIS` | Moon phases used in the animation | 8 emojis |
| `BACKGROUND` | Background color | `(30, 30, 30)` |

Changing these values will affect the appearance and resolution of the final animation.

## Credits

**Bad Apple!!** is from the Touhou Project.

This is an unofficial fan-made project created for learning and experimentation. All rights to the original music and video belong to their respective owners.