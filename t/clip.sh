# clip.sh name wav out
set -e
n=$1; w=$2; o=$3; D=/home/claude/mov/$n; c=$(ls $D/*.jpg | wc -l); T=$(python3 -c "print($c/30)")
ffmpeg -v error -y -loop 1 -framerate 30 -t 1.3 -i /tmp/${n}_card.png -framerate 30 -i $D/%05d.jpg -i /tmp/${n}_badge.png -i $w -filter_complex "[1:v][2:v]overlay,setsar=1,format=yuv420p,fade=t=out:st=$(python3 -c "print($T-.5)"):d=0.5[f];[0:v]setsar=1,format=yuv420p,fade=t=in:d=0.15[c];[c][f]concat=n=2:v=1[v];[3:a]adelay=1300|1300[a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 23 -maxrate 7000k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest $o
ls -la $o | cut -c20-; ffprobe -v error -show_entries format=duration -of csv=p=0 $o
