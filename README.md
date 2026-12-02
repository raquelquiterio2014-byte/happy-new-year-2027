# Happy New Year 2027

A New Year greeting animation by Raquel Cruz, rendered with Python, Pillow and FFmpeg.

![Greeting card](preview.jpg)

## Features

- Source code opening followed by an English greeting card.
- White and gray design, colorful fireworks, and a golden champagne toast.
- MP4 output: 1080 × 1350, 24 fps, 30 seconds, without audio.
- Self-contained drawing code; no external image assets or API keys.

## Run

Install Python 3.10+ and FFmpeg (including libx264), and ensure `ffmpeg` is on PATH.

```sh
python -m pip install -r requirements.txt
python render.py
```

Bundled DejaVu fonts support Windows and Linux. Their license is in `fonts/LICENSE.txt`.
The script generates `Happy_New_Year_2027_Final.mp4` and `final_preview.jpg` beside the source.

The opening scrolls through the drawing functions; the complete renderer is available in `render.py`.

## Files

- `render.py`: complete renderer and drawing functions.
- `Happy_New_Year_2027_Final.mp4`: rendered video.
- `preview.jpg`: card preview.

Copyright © 2026 Raquel Cruz. No software license is granted for the project source; bundled fonts retain their own license.
