# takes cut by hand: name: [(start, length, fade-out)]
import subprocess,os
T={'shatter':[(0,1.5,.6),(2.9,.62,.25),(6.34,.65,.2)],'fire':[(1.14,1.9,1.0)],'gong':[(.52,5.2,4.2)],'bell':[(0,6.2,5.0)],'coin':[(2.05,.62,.25),(4.74,.6,.25),(6.04,.72,.3),(3.05,.55,.25)],'page':[(1.88,.95,.4),(3.38,1.15,.4),(5.88,1.1,.4)],'bite':[(.52,.62,.25),(6.68,.32,.12)],'curse':[(.1,2.1,1.2)],'heal':[(.55,1.7,1.0),(3.08,1.7,1.0),(6.55,1.4,.8)],'melt':[(.42,1.5,.8),(3.0,1.5,.8),(5.5,1.5,.8)]}
for n,l in T.items():
    for f in os.listdir('cut'):
        if f.rsplit('_',1)[0]==n:os.remove('cut/'+f)
    for i,(s,d,o) in enumerate(l):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-t',str(d),'-i',f'raw/{n}.mp3','-af',f'aformat=channel_layouts=mono,afade=t=in:d=0.004,afade=t=out:st={d-o}:d={o}:curve=qsin,alimiter=limit=0.9:level=0,dynaudnorm=f=500:m=3:p=0.85' if n in('coin','heal','melt','page') else f'aformat=channel_layouts=mono,afade=t=in:d=0.003,afade=t=out:st={d-o}:d={o}:curve=qsin,alimiter=limit=0.9:level=0','-c:a','libmp3lame','-b:a','80k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',f'cut/{n}_{i}.mp3'],check=True)
