# ASCII Video Player with Audio 🎬

A Python-based ASCII Video Player that converts normal video frames into ASCII characters and displays them in real time using Pygame. It also plays the original video's audio simultaneously, creating a unique terminal-inspired visual experience.

## ✨ Features

- **ASCII Video Rendering:** Converts video frames into ASCII characters.
- **Audio Playback:** Plays extracted audio alongside the ASCII video.
- **Real-Time Processing:** Uses OpenCV to process video frames.
- **Brightness Normalization:** Improves the visual appearance of ASCII output.
- **Customizable Resolution:** Adjust the number of ASCII columns.
- **Keyboard Controls:** Press `ESC` to exit the player.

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
├── eye.mp4          # Original video
├── audio.wav        # Extracted audio
├── sound.py         # Main Python application
└── README.md        # Project documentation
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

Run this command in the project directory:

```bash
ffmpeg -i eye.mp4 -vn -acodec pcm_s16le -ar 44100 -ac 2 audio.wav
```

## ▶️ How to Run

Start the ASCII Video Player:

```bash
python sound.py
```

The application will display the video as ASCII characters while playing its audio.

Press `ESC` to close the application.

## 🎨 ASCII Character Mapping

The application uses the following characters to represent different brightness levels:

```text
 .:-=+*#%@
```

Darker pixels are represented by lighter characters, while brighter pixels use denser characters.

## 🔧 Customization

You can customize the ASCII output by changing the following settings in `sound.py`:

```python
COLS = 140
ASCII_CHARS = " .:-=+*#%@"
```

- `COLS`: Controls the horizontal resolution of the ASCII video.
- `ASCII_CHARS`: Defines the characters used for brightness mapping.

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