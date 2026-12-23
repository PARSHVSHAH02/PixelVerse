# ASCII Pixel (Python)

A clean, runnable implementation of the same core idea as the referenced public repository: convert video frames into ASCII characters in a Pygame window.

## Features
- Grayscale ASCII video playback (`eye.py`)
- Original RGB colour-preserving ASCII playback (`colour_eye.py`)
- Automatically keeps the video's aspect ratio
- Uses the source video's FPS (falls back to 30 FPS)
- Press **Esc** or close the window to exit

## Setup (Windows / VS Code)
1. Install Python 3.10+ and VS Code.
2. Extract this ZIP and open the `Ascii-Pixel-Project` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in that terminal, then activate again.

5. Install packages:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

## Add a video
Copy an MP4 video into this folder and name it `eye.mp4`, or pass a video path as an argument.

## Run
Grayscale:
```powershell
python eye.py
```
Colour:
```powershell
python colour_eye.py
```
Or specify a video:
```powershell
python colour_eye.py "C:\Videos\my-video.mp4"
```

## Notes
- The original repository listing contains `README.md`, `colour_eye.py`, `eye.py`, and `eye.mp4`. The repository README lists Python, OpenCV, NumPy and Pygame as its stack.
- This ZIP contains equivalent, cleaned-up Python source and setup instructions. It does **not** include the repository's `eye.mp4` media asset; add your own video as described above.
- Keep any attribution/license notices required by the upstream repository if you use or adapt its work. Check the repository's current license before redistribution.
