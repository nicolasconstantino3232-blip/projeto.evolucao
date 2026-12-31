# junta_cena.sh <pasta dos quadros> <saida.mp4>: som + quadros na ordem dos cortes, 1080x1920
cd "$(dirname "$0")"; P=$1; O=$2; python3 cena_som.py ${O%.mp4}.wav | tail -15; T=$(mktemp -d); i=0
for c in $(python3 -c "import falas; print(*falas.INI)"); do for f in $P/x_$c/j*.jpg; do ln -s $f $T/$(printf %05d $i).jpg; i=$((i+1)); done; done; echo quadros $i
ffmpeg -y -loglevel error -framerate 30 -i $T/%05d.jpg -i ${O%.mp4}.wav -vf scale=1080:1920:flags=lanczos -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -shortest $O && echo VIDEO; rm -r $T
