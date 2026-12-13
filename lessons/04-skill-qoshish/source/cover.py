from playwright.sync_api import sync_playwright
JS="""
frame(9.5); const R2=document.getElementById('s2'); document.getElementById('sub').style.opacity=0;
R2.querySelector('.cap').style.opacity=0; R2.querySelector('.note').style.opacity=0;
R2.querySelectorAll('.badge').forEach(b=>b.style.opacity=0);
R2.querySelector('.brand .lt').textContent='· 04-dars';
const h=R2.querySelector('.head'); h.innerHTML="Skillni Claude'ga <span class='g'>qanday qo'shamiz?</span>"; h.style.fontSize='84px';
const sub=document.createElement('div'); sub.style.cssText='position:absolute;left:74px;top:480px;font-size:42px;font-weight:600;color:#5B6578;width:900px'; sub.innerHTML='3 qadamda: <b style="color:#0F172A">Plugins → Skills → Qo\\'shish</b>'; R2.appendChild(sub);
R2.querySelector('.persp > .t3').style.top='700px';
"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--disable-gpu"])
    pg=b.new_page(viewport={"width":1080,"height":1920}); pg.goto("file:///home/claude/lesson04/video.html?cover=1"); pg.wait_for_timeout(500)
    pg.evaluate(JS); pg.wait_for_timeout(300)
    pg.screenshot(path="/home/claude/lesson04/cover.jpg",type="jpeg",quality=93); b.close()
