set -e
S=raw/src.mp4
ex(){ # name ss dur outdur vf
  mkdir -p clips/$1; rm -f clips/$1/*.jpg
  ffmpeg -y -loglevel error -ss $2 -t $3 -i ${6:-$S} -an -vf "$5,setpts=PTS*$4/$3,fps=30" -q:v 3 -frames:v $(python3 -c "print(int($4*30)+2)") clips/$1/%04d.jpg
  echo $1 $(ls clips/$1|wc -l)
}
ex c1 31 12 6.6 "crop=1200:560:0:40,scale=960:-2"
ex c2a 83 4 4.8 "crop=1200:820:380:60,scale=840:-2"
ex c2b 90 8 5.9 "crop=800:320:150:160,scale=960:-2"
ex c3 134 22 6.3 "crop=902:420:1000:20,split[a][b];[b]crop=265:300:0:120,boxblur=14[bl];[a][bl]overlay=0:120,scale=960:-2"
ex c4 176 11 9.4 "crop=1000:500:640:330,scale=960:-2"
ex c5 240 12 6.1 "crop=900:300:700:380,scale=960:-2"
ex c6 296 12 5.0 "crop=980:816:560:100,scale=864:-2"
mkdir -p clips/raw clips/ed; rm -f clips/raw/* clips/ed/*
ffmpeg -y -loglevel error -i raw/raw.mp4 -an -vf "fps=30,scale=640:-2" -q:v 3 clips/raw/%04d.jpg
ffmpeg -y -loglevel error -i raw/edited.mp4 -an -vf "fps=30,scale=540:-2" -q:v 3 clips/ed/%04d.jpg
ls clips/raw|wc -l; ls clips/ed|wc -l
