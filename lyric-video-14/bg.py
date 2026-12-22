# peeche ki chalti footage ke frames: python3 bg.py
import subprocess,os
from concurrent.futures import ThreadPoolExecutor
S=[(0,1.6,'99841',2,.5,.45,1.15),(1.6,4.52,'4331',1.5,.45,.5,1.25),(4.52,8.24,'99841',9,.5,.45,1.15),(8.24,10.64,'100417',.8,.5,.5,1.0),(10.64,13.7,'41575',4,.5,.5,1.35),(13.7,17.0,'1594',8,.5,.8,1.35),
(17.0,20.12,'4433',11,.5,.5,1.2),(20.12,23.06,'4331',8,.5,.7,1.25),(23.06,26.0,'99841',15,.5,.45,1.15),(26.0,29.2,'100228',3,.45,.5,1.2),(29.2,32.42,'4433',17,.55,.5,1.2),(32.42,35.0,'99841',5,.5,.45,1.15)]
def shot(k):
    a,b,c,at,cx,cy,sat=S[k];f0,n=round(a*30),round(b*30)-round(a*30)
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(at),'-i',f'clips/{c}.mp4','-an','-vf',f"setpts=N/30/TB,crop='min(iw,ih)':'min(iw,ih)':(iw-ow)*{cx}:(ih-oh)*{cy},scale=1080:1080,eq=contrast=1.1:saturation={sat}",'-frames:v',str(n),'-start_number',str(f0),'-q:v','3','build/bg/%05d.jpg'],check=True)
with ThreadPoolExecutor(3) as e:list(e.map(shot,range(len(S))))
m=[i for i in range(1050) if not os.path.exists(f'build/bg/{i:05d}.jpg')];assert not m,('frames kam hain',m[:5]);print('ok')
