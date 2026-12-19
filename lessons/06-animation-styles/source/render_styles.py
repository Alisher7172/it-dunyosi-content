import os, cv2, numpy as np
from multiprocessing import Process
from playwright.sync_api import sync_playwright
FPS=30; N=140
themes=['pixel','neon','blueprint','paper','vector']
def work(ths):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--disable-gpu"])
        pg=b.new_page(viewport={"width":720,"height":1280}); pg.goto("file:///home/claude/lesson06/scene.html"); pg.wait_for_timeout(300)
        for th in ths:
            d=f'/home/claude/lesson06/sty_{th}'; os.makedirs(d,exist_ok=True)
            for i in range(N):
                pg.evaluate(f"frame({i/FPS},'{th}')")
                pg.screenshot(path=f"{d}/{i+1:04d}.png")
        b.close()
if __name__=="__main__":
    ps=[Process(target=work,args=(themes[:3],)),Process(target=work,args=(themes[3:],))]
    [p.start() for p in ps]; [p.join() for p in ps]
    # pixelate
    d='/home/claude/lesson06/sty_pixel'
    for i in range(N):
        f=f'{d}/{i+1:04d}.png'; im=cv2.imread(f)
        sm=cv2.resize(im,(144,256),interpolation=cv2.INTER_AREA)
        q=(np.round(sm/255*5)/5*255).astype(np.uint8)
        big=cv2.resize(q,(720,1280),interpolation=cv2.INTER_NEAREST)
        cv2.imwrite(f.replace('.png','.jpg'),big,[cv2.IMWRITE_JPEG_QUALITY,92])
    for th in themes[1:]:
        d=f'/home/claude/lesson06/sty_{th}'
        for i in range(N):
            f=f'{d}/{i+1:04d}.png'; cv2.imwrite(f.replace('.png','.jpg'),cv2.imread(f),[cv2.IMWRITE_JPEG_QUALITY,90])
