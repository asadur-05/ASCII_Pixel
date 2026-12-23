# ASCII Video Player 🎬

A Python-based project that transforms ordinary video into ASCII art in real time. It offers both colourful and black-and-white ASCII video rendering, along with a separate audio playback test.

## ✨ Features

- **Color ASCII Video:** Converts video frames into ASCII characters while preserving their original colours.
- **Black & White ASCII Video:** Converts video frames into grayscale ASCII characters.
- **Real-Time Processing:** Processes video frames using OpenCV.
- **Brightness Normalization:** Improves the appearance of ASCII output.
- **Customizable Resolution:** Adjust the number of ASCII columns.
- **Audio Testing:** A separate Python script to test audio playback functionality.

## 🛠️ Technologies Used

- Python
- OpenCV
- Pygame
- NumPy
- FFmpeg

## 📁 Project Structure

```text
Ascii-Pixel/
│
├── audio.wav          # Extracted audio file
├── colour_eye.py      # Colorful ASCII video player
├── eye.mp4            # Original video
├── eye.py             # Black & white ASCII video player
├── sound.py           # Audio playback testing
├── README.md          # Project documentation
└── .gitignore         # Git ignored files
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Ascii-Pixel
```

### 2. Install Required Libraries

```bash
pip install opencv-python numpy pygame-ce
```

### 3. Install FFmpeg

Install FFmpeg to extract audio from the original video.

### 4. Extract Audio

Run the following command inside the project directory:

```bash
ffmpeg -i eye.mp4 -vn -acodec pcm_s16le -ar 44100 -ac 2 audio.wav
```

## ▶️ How to Run

### 1. Colorful ASCII Video

```bash
python colour_eye.py
```

Displays the video using ASCII characters with original pixel colours.

### 2. Black & White ASCII Video

```bash
python eye.py
```

Displays the video using grayscale ASCII characters.

### 3. Audio Test

```bash
python sound.py
```

Runs the separate audio playback test to verify that sound is working.

## 🎨 ASCII Character Mapping

The project uses the following characters to represent different brightness levels:

```text
 .:-=+*#%@
```

The characters are selected according to the brightness of individual video pixels.

## 🔧 Customization

You can customize the ASCII output by changing these settings in the Python files:

```python
COLS = 140
ASCII_CHARS = " .:-=+*#%@"
```

- **COLS:** Controls the horizontal resolution of the ASCII video.
- **ASCII_CHARS:** Defines the characters used for brightness mapping.

## 📌 Requirements

- Python 3.10 or later
- OpenCV
- Pygame
- NumPy
- FFmpeg
- A compatible video file (`.mp4`)

## 👨‍💻 Author

**Md Asadur Rahaman**

---

*Turning ordinary videos into ASCII art, one frame at a time.*