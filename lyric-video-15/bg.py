# Footage ke frames, cinematic chaurai aur ek rang me: python3 bg.py
import subprocess,os,glob
from concurrent.futures import ThreadPoolExecutor
# start, end, clip, kahan se, crop y, gamma (1 se zyada = roshan)
S=[(0,1.6,'939',2,.3,1.1),(1.6,4.52,'100118',2.5,.25,1.35),(4.52,8.24,'4748',.6,.2,.8),(8.24,10.64,'4624',.5,.5,1.0),(10.64,13.7,'4636',3,.4,1.0),(13.7,17.0,'4708',2,.3,.75),
(17.0,20.12,'1056',8,.5,1.0),(20.12,23.06,'4829',3,.4,1.0),(23.06,26.0,'4664',.5,.6,1.2),(26.0,29.2,'100112',1.5,.2,1.4),(29.2,32.42,'4661',1,.3,1.05),(32.42,35.0,'4511',1.2,.3,.95)]
for f in glob.glob('build/bg/*.jpg'):os.remove(f)
def shot(k):
    a,b,c,at,cy,g=S[k];f0,n=round(a*30),round(b*30)-round(a*30)
    vf=(f"setpts=N/30/TB,crop=iw:'trunc(iw*714/1320/2)*2':0:(ih-oh)*{cy},scale=1452:786:flags=lanczos,format=gray,normalize=blackpt=black:whitept=white:smoothing=50:strength=0.7,eq=gamma={g}:contrast=1.08,"
        "format=gbrp,lutrgb=r='10+val*0.90':g='34+val*0.77':b='38+val*0.62',noise=alls=7:allf=t")
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(at),'-i',f'clips/{c}.mp4','-an','-vf',vf,'-frames:v',str(n),'-start_number',str(f0),'-q:v','2','build/bg/%05d.jpg'],check=True)
with ThreadPoolExecutor(3) as e:list(e.map(shot,range(len(S))))
m=[i for i in range(1050) if not os.path.exists(f'build/bg/{i:05d}.jpg')];assert not m,('frames kam hain',m[:5]);print('ok')
