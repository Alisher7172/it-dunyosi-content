# Code-drawn styles (free, no AI tokens)
Needs: Python 3, `pip install playwright opencv-python numpy`, `playwright install chromium`.
Run in this folder:  `python3 render_styles.py`
Output: folders sty_pixel, sty_neon, sty_blueprint, sty_paper, sty_vector (140 jpg frames each, 720x1280).
Make a video: `ffmpeg -framerate 30 -i sty_neon/%04d.jpg -c:v libx264 -pix_fmt yuv420p neon.mp4`
New style = add an entry to the TH object in scene.html (CSS colors) and its name to `themes` in render_styles.py.
Note: render_styles.py uses the system Chrome path /usr/bin/google-chrome; change executable_path (or remove it) on your PC.
