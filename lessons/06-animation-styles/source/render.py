import os, sys
from multiprocessing import Process
from playwright.sync_api import sync_playwright
FPS=30; END=52.2; TOTAL=int(END*FPS)
def work(idx):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--disable-gpu","--allow-file-access-from-files"])
        pg=b.new_page(viewport={"width":1080,"height":1920}); pg.goto("file:///home/claude/lesson06/video.html"); pg.wait_for_timeout(800)
        for i in idx:
            pg.evaluate(f"frameAsync({i/FPS})")
            pg.screenshot(path=f"/home/claude/lesson06/frames/f{i+1:05d}.jpg",type="jpeg",quality=92)
        b.close()
if __name__=="__main__":
    os.makedirs("/home/claude/lesson06/frames",exist_ok=True)
    ps=[Process(target=work,args=(range(k,TOTAL,2),)) for k in range(2)]
    [q.start() for q in ps]; [q.join() for q in ps]
