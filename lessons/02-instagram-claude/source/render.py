import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
(HERE/"frames").mkdir(exist_ok=True)
from playwright.sync_api import sync_playwright
FPS=30; T=38.0; N=int(T*FPS)
w=int(sys.argv[1]); nw=int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--disable-gpu"])
    pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file://"+str(HERE/"index.html")); pg.wait_for_timeout(500)
    for i in range(w,N,nw):
        pg.evaluate(f"render({i/FPS})")
        pg.screenshot(path=str(HERE/"frames"/f"f{i:05d}.jpg"),type="jpeg",quality=92)
    b.close()
