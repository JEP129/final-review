# 影片更新時執行：python build/videos.py，把 ../有機教學影片 的成片複製成 videos/gNN.mp4，並做封面與長度表。之後再跑 build.py
import re, json, shutil, subprocess, pathlib, imageio_ffmpeg
from concurrent.futures import ThreadPoolExecutor
SITE=pathlib.Path(__file__).parent.parent; SRC=SITE.parent/'有機教學影片'; OUT=SITE/'videos'; OUT.mkdir(exist_ok=True); FF=imageio_ffmpeg.get_ffmpeg_exe()
def one(f):
    m=re.match(r'第(\d\d)課_(.+)\.mp4',f.name); k='g'+m[1]; d=OUT/f'{k}.mp4'
    if not d.exists() or d.stat().st_size!=f.stat().st_size or d.stat().st_mtime<f.stat().st_mtime: shutil.copy2(f,d)
    t=re.search(r'Duration: (\d+):(\d+):(\d+)',subprocess.run([FF,'-i',str(d)],capture_output=True).stderr.decode('utf-8','replace')); s=int(t[1])*3600+int(t[2])*60+int(t[3])
    subprocess.run([FF,'-y','-v','error','-ss',str(s*.3),'-i',str(d),'-frames:v','1','-vf','scale=960:-2,drawbox=x=0:y=ih*0.836:w=iw:h=ih*0.17:color=0x14233f:t=fill','-q:v','5',str(OUT/f'{k}.jpg')],check=True)
    return k,[m[2],s]
with ThreadPoolExecutor(4) as p: R=dict(p.map(one,sorted(SRC.glob('第*課_*.mp4'))))
(OUT/'list.json').write_text(json.dumps(R,ensure_ascii=False,indent=0),encoding='utf-8'); print(len(R),'支',round(sum(f.stat().st_size for f in OUT.iterdir())/1e6),'MB')
