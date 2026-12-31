#!/bin/bash
# grid.sh clip.mp4 out.jpg [step] [cols] [size]: every n-th frame of a clip on one sheet
ffmpeg -v error -y -i "$1" -vf "select='not(mod(n\,${3:-3}))',scale=${5:-300}:-1,drawtext=text='%{n}':x=6:y=6:fontsize=20:fontcolor=white,tile=${4:-6}x$(python3 -c "import subprocess,math;n=int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0','$1'],capture_output=True,text=True).stdout.strip().strip(','));print(math.ceil(math.ceil(n/${3:-3})/${4:-6}))")" -frames:v 1 -vsync 0 "$2"
