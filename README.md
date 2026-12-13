# IT Dunyosi — kontent ombori

Instagram **@si_dunyosi** uchun o'zbek tilidagi IT ta'lim kontenti. Har bir dars alohida papkada.

## Tuzilma

```
brand/                      logotip (PNG + SVG), ranglar
tools/make_cover.py         muqova (cover) generatori
lessons/
  NN-nomi/
    caption.md              Instagram matni (izoh + hashtaglar)
    script-uz.md            voiceover skripti (video bo'lsa)
    cover.jpg               Reel muqovasi (1080x1920)
    slides/ yoki reel.mp4   tayyor natija
    audio/                  ElevenLabs ovozi
    source/                 qayta yaratish uchun manba
posts-log.md                nashr jurnali (media_id lar)
```

## Darslar

| № | Mavzu | Format |
|---|-------|--------|
| 01 | AI nima? | Carousel, 6 slayd |
| 02 | Instagramni Claude'ga ulash | Reel, 38 soniya, o'zbekcha ovoz |

## Brend

- Ranglar: `#0B1E3F` (fon), `#22D3EE` → `#34D399` (urg'u gradienti), oq matn
- Shrift: Montserrat (sarlavha), Inter (matn)
- Format: Carousel 1080x1350, Reel 1080x1920

## Yangi dars qo'shish

1. `lessons/NN-nomi/` papkasini yarating (raqamni oshiring).
2. `caption.md` va (video bo'lsa) `script-uz.md` yozing.
3. Reel: `lessons/02-instagram-claude/source/` ni nusxa qilib, `index.html` dagi matn va vaqtlarni (sahnalar `B`, gaplar `S`) yangi ovozga moslang, so'ng:
   ```
   cd lessons/NN-nomi/source
   python3 render.py 0 2 & python3 render.py 1 2; wait
   ffmpeg -framerate 30 -i frames/f%05d.jpg -i ../audio/voiceover-uz.mp3 \
     -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -shortest ../reel.mp4
   ```
   (Playwright va Google Chrome kerak.)
4. Carousel: `lessons/01-ai-nima/source/make_slides.py` namuna (`rsvg-convert` kerak).
5. **Muqova (cover):** har bir Reel uchun yarating va `reel.mp4` bilan birga joylang:
   ```
   python3 tools/make_cover.py lessons/NN-nomi/cover.jpg --lesson NN --line1 "Birinchi qator" --line2 "Ikkinchi qator" --tag "qisqa izoh"
   ```
   Reel nashr qilinganda `cover_url` sifatida shu faylning ommaviy havolasi beriladi
   (muqovani nashrdan keyin API orqali almashtirib bo'lmaydi, shuning uchun u avval tayyor bo'lishi kerak).
6. Nashrdan so'ng `posts-log.md` ga media_id qo'shing.

## Nashr

Instagram faqat ommaviy havolani qabul qiladi, shuning uchun fayllar shu ommaviy ombordan
`https://raw.githubusercontent.com/<egasi>/it-dunyosi-content/main/<fayl yo'li>` orqali beriladi.
Bu ombordagi hamma narsa ommaviy: parol, token yoki maxfiy kalitlarni **hech qachon** qo'shmang.
