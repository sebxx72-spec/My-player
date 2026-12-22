# Footage ke frames, cinematic chaurai aur ek rang me: python3 bg.py
import subprocess,os,glob
from concurrent.futures import ThreadPoolExecutor
# start, end, clip, kahan se, crop x, gamma (1 se zyada = roshan)
S=[(0,3.03,'44495',1,.35,1.1),(3.03,5.1,'4257',.55,.5,.8),(5.1,7.27,'367',.3,.75,.95),(7.27,9.6,'4702',.6,.6,.85),(9.6,12.07,'4756',.6,.4,1.0),(12.07,14.1,'4530',13,.6,.85),
(14.1,16.1,'100117',2.5,.2,1.5),(16.1,18.27,'100852',2,.25,1.2),(18.27,20.27,'100926',.2,.4,1.1),(20.27,22.2,'4856',4,.5,.95),(22.2,24.1,'4825',6,.35,.95)]
N=round(S[-1][1]*30)
open('build/cuts.js','w').write('window.CUTS='+str([s[0] for s in S]+[99])+';')
for f in glob.glob('build/bg/*.jpg'):os.remove(f)
def shot(k):
    a,b,c,at,cx,g=S[k];f0,n=round(a*30),round(b*30)-round(a*30)
    vf=(f"setpts=N/30/TB,crop='trunc(ih*1.5/2)*2':ih:(iw-ow)*{cx}:0,scale=1320:880:flags=lanczos,format=gray,normalize=blackpt=black:whitept=white:smoothing=50:strength=0.7,eq=gamma={g}:contrast=1.08,"
        "format=gbrp,lutrgb=r='44+val*0.72':g='8+val*0.74':b='13+val*0.68',noise=alls=7:allf=t")
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(at),'-i',f'clips/{c}.mp4','-an','-vf',vf,'-frames:v',str(n),'-start_number',str(f0),'-q:v','2','build/bg/%05d.jpg'],check=True)
with ThreadPoolExecutor(3) as e:list(e.map(shot,range(len(S))))
m=[i for i in range(N) if not os.path.exists(f'build/bg/{i:05d}.jpg')];assert not m,('frames kam hain',m[:5]);print('ok')
