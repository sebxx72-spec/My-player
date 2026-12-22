# Poori video: python3 build.py [bg|text|mix]   (bg = footage, text = lyrics, mix = jodna)
import subprocess,sys,os,json
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# start, end, clip, clip me kahan se (s), crop x (0-1), crop y (0-1), roshni, rang, crop zoom
S=[(0,4.52,'18308',7.3,.40,.5,-.10,.55,1.0),(4.52,8.24,'41575',2.0,.5,.5,.03,.75,1.0),(8.24,10.64,'100417',.8,.5,.4,-.03,.45,1.0),
(10.64,13.70,'40047',4.5,.62,.5,.05,.85,1.25),(13.70,17.0,'1594',8.0,.5,.86,.0,.85,1.0),(17.0,20.12,'4433',12.0,.5,.5,.0,.8,1.0),
(20.12,23.06,'100228',3.0,.45,.5,-.08,.7,1.0),(23.06,26.0,'3147',6.0,.45,.5,.02,.85,1.0),(26.0,29.2,'4331',11.0,.5,.9,-.01,.7,1.0),
(29.2,32.42,'18308',15.9,.40,.5,-.10,.55,1.0),(32.42,35.0,'2509',1.0,.4,.5,-.14,.6,1.0)]
FPS=30
def shot(k):
    a,b,c,at,cx,cy,br,sat,z=S[k];f0,f1=round(a*FPS),round(b*FPS);n=f1-f0
    sp='setpts=PTS/1.35,fps=30' if k==0 else f'setpts=N/{FPS}/TB'  # pehla shot tez, taake dil poora bane
    # 24/25 fps footage 30 fps par chalti hai: halki slow motion, koi jhatka nahi
    vf=(f"{sp},crop='min(iw,ih)/{z}':'min(iw,ih)/{z}':(iw-ow)*{cx}:(ih-oh)*{cy},scale=w='2*trunc((1100+60*n/{n})/2)':h=-2:eval=frame:flags=bicubic,crop=1080:1080,"
        f"eq=brightness={br}:contrast=1.08:saturation={sat},colorbalance=rs=-.03:bs=.05:rm=.02:bm=-.01:rh=.06:gh=.02:bh=-.06,"
        "vignette=PI/5,noise=alls=4:allf=t,setsar=1,format=yuv420p")
    subprocess.run(['ffmpeg','-y','-v','error','-ss',str(at),'-i',f'clips/{c}.mp4','-an','-vf',vf,'-frames:v',str(n),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','12',f'build/s{k:02d}.mp4'],check=True)
    got=int(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'build/s{k:02d}.mp4'],capture_output=True,text=True).stdout.strip().strip(','))
    assert got==n,f'shot {k} ({c}): {got} frames, chahiye {n}. Clip pehle se shuru karo'
    return n
def bg():
    os.makedirs('build',exist_ok=True)
    with ThreadPoolExecutor(3) as e:print('frames',sum(e.map(shot,range(len(S)))))
    open('build/l.txt','w').write(''.join(f"file 's{k:02d}.mp4'\n" for k in range(len(S))))
    subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i build/l.txt -c copy build/bg.mp4',shell=True,check=True)
def text(): subprocess.run(['node','text.js'],check=True)
def mix():
    subprocess.run(['ffmpeg','-y','-v','error','-i','build/bg.mp4','-framerate','30','-i','build/t/%05d.png','-i','assets/song.wav','-filter_complex',
     "[0][1]overlay=0:640:format=auto,fade=t=out:st=34.6:d=0.4,format=yuv420p[v]",
     '-map','[v]','-map','2:a','-t','35','-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','28M','-profile:v','high','-c:a','aac','-b:a','192k','-movflags','+faststart','out/video.mp4'],check=True)
for x in sys.argv[1:] or ['bg','text','mix']:{'bg':bg,'text':text,'mix':mix}[x]()
