import os
from multiprocessing import Process
from playwright.sync_api import sync_playwright
FPS=30; N=int(70.3*FPS)
os.makedirs('/home/claude/lesson05hi/frames',exist_ok=True)
def work(k,m):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--disable-gpu","--allow-file-access-from-files"])
        pg=b.new_page(viewport={"width":1080,"height":1920}); pg.goto("file:///home/claude/lesson05hi/video.html"); pg.wait_for_timeout(500)
        for i in range(k,N,m):
            pg.evaluate(f"frameAsync({i/FPS})"); pg.screenshot(path=f"/home/claude/lesson05hi/frames/f{i:05d}.jpg",type="jpeg",quality=92)
        b.close()
if __name__=="__main__":
    ps=[Process(target=work,args=(k,2)) for k in range(2)]
    [p.start() for p in ps]; [p.join() for p in ps]
