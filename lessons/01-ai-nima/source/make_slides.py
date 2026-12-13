import subprocess, html
W,H=1080,1350
def esc(s): return html.escape(s, quote=False)
def lines(ls, x, y, size, fill="#FFFFFF", weight="400", lh=1.35, anchor="start"):
    out=[]
    for i,l in enumerate(ls):
        out.append(f'<text x="{x}" y="{y+i*size*lh:.0f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{esc(l)}</text>')
    return "\n".join(out)
def frame(n, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1E3F"/><stop offset="1" stop-color="#123C7A"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#34D399"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<circle cx="980" cy="120" r="260" fill="none" stroke="#22D3EE" stroke-opacity="0.10" stroke-width="3"/>
<circle cx="980" cy="120" r="190" fill="none" stroke="#22D3EE" stroke-opacity="0.10" stroke-width="3"/>
<text x="70" y="100" font-size="34" font-weight="700" fill="url(#ac)" letter-spacing="3">&lt;/&gt; IT DUNYOSI</text>
{body}
<text x="70" y="1290" font-size="28" fill="#9FB3D1">{n}/6</text>
<text x="1010" y="1290" font-size="28" fill="#9FB3D1" text-anchor="end">@si_dunyosi</text>
</svg>'''
def bar(y, h=8): return f'<rect x="70" y="{y}" width="140" height="{h}" rx="4" fill="url(#ac)"/>'
slides=[]
# 1 cover
slides.append(frame(1, lines(["AI nima?"],70,640,190,"#FFFFFF","700")
 + bar(700)
 + lines(["Sun'iy intellekt","5 daqiqada tushuntirildi"],70,800,64,"#22D3EE","700",1.3)
 + lines(["Surib ko'ring →"],70,1100,40,"#9FB3D1")))
# 2 definition
slides.append(frame(2, lines(["Sun'iy intellekt"],70,300,92,"#FFFFFF","700")
 + bar(340)
 + lines(["AI (Artificial Intelligence) —","kompyuterni odamga xos ishlarni","bajarishga o'rgatish:","","• o'rganish","• tushunish","• qaror qabul qilish"],70,460,56,"#E6EEF9","400",1.45)))
# 3 how
slides.append(frame(3, lines(["Qanday ishlaydi?"],70,300,92,"#FFFFFF","700")
 + bar(340)
 + lines(["AI dasturlanmaydi qoidalar bilan,","u misollardan o'rganadi."],70,450,50,"#E6EEF9")
 + '<g font-size="40" font-weight="700" text-anchor="middle" fill="#0B1E3F">'
 + '<rect x="70" y="700" width="260" height="160" rx="24" fill="url(#ac)"/><text x="200" y="792" >Ma\'lumot</text>'
 + '<rect x="410" y="700" width="260" height="160" rx="24" fill="url(#ac)"/><text x="540" y="792">Model</text>'
 + '<rect x="750" y="700" width="260" height="160" rx="24" fill="url(#ac)"/><text x="880" y="792">Natija</text></g>'
 + '<g stroke="#22D3EE" stroke-width="8" stroke-linecap="round" fill="none"><line x1="345" y1="780" x2="395" y2="780"/><line x1="685" y1="780" x2="735" y2="780"/></g>'
 + lines(["Minglab rasm, matn va raqamlardan","qonuniyatlarni topadi va bashorat qiladi."],70,990,44,"#9FB3D1")))
# 4 examples
slides.append(frame(4, lines(["Hayotda qayerda?"],70,300,92,"#FFFFFF","700")
 + bar(340)
 + lines(["📱 Telefondagi ovozli yordamchi","🌐 Tarjimon ilovalari","▶ YouTube tavsiyalari","💬 ChatGPT, Claude kabi chatbotlar","🚗 O'zi haydaydigan mashinalar"],70,470,48,"#E6EEF9","400",1.9)))
# 5 hierarchy
slides.append(frame(5, lines(["AI turlari"],70,300,92,"#FFFFFF","700")
 + bar(340)
 + '<circle cx="540" cy="820" r="400" fill="#22D3EE" fill-opacity="0.12" stroke="#22D3EE" stroke-width="4"/>'
 + '<circle cx="540" cy="900" r="290" fill="#34D399" fill-opacity="0.15" stroke="#34D399" stroke-width="4"/>'
 + '<circle cx="540" cy="980" r="170" fill="#FFFFFF" fill-opacity="0.18" stroke="#FFFFFF" stroke-width="4"/>'
 + '<g font-weight="700" text-anchor="middle" fill="#FFFFFF"><text x="540" y="570" font-size="42">Sun\'iy intellekt (AI)</text><text x="540" y="740" font-size="38" fill="#BFF3E0">Machine Learning</text><text x="540" y="990" font-size="40">Deep</text><text x="540" y="1040" font-size="40">Learning</text></g>'))
# 6 CTA
slides.append(frame(6, lines(["Keyingi dars:"],70,400,64,"#9FB3D1")
 + lines(["Machine Learning","nima?"],70,520,84,"#FFFFFF","700",1.2)
 + bar(780)
 + lines(["✔ Obuna bo'ling","✔ Saqlab qo'ying","✔ Do'stingizga yuboring"],70,900,54,"#22D3EE","700",1.6)))
for i,s in enumerate(slides,1):
    open(f"../slides/slide{i}.svg","w").write(s)
    subprocess.run(["rsvg-convert","-w",str(W),"-h",str(H),f"../slides/slide{i}.svg","-o",f"../slides/slide{i}.png"],check=True)
print("ok")
