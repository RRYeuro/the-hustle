import numpy as np,soundfile as sf,json,subprocess,base64
from kokoro_onnx import Kokoro
k=Kokoro('voice/k.onnx','voice/v.bin')
L=[("What's good? You made it out here.","What's good? You made it out here."),("I used to run this field. Now I run this block.","I used to run this field. Now, I run this block."),("You need something, or you just standing here?","You need something? Or you just standin' here?"),("Watch that car. It came by twice already.","Watch that car. It came by twice already.")]
print([v for v in k.get_voices() if v.startswith('am')])
a=k.get_voice_style('am_onyx');b=k.get_voice_style('am_fenrir');v=a*.6+b*.4
out=[]
for i,(t,s) in enumerate(L):
    x,sr=k.create(s,voice=v,speed=.98,lang='en-us');
    w=np.flatnonzero(np.abs(x)>.01);x=x[max(0,w[0]-600):w[-1]+3000];x=x/np.abs(x).max()*.9;sf.write(f'voice/l{i}.wav',x,sr)
    subprocess.run(f'ffmpeg -y -loglevel error -i voice/l{i}.wav -af "asetrate={sr}*0.93,aresample=24000,atempo=1.04,bass=g=3:f=130" -ac 1 -b:a 48k voice/l{i}.mp3 && ffmpeg -y -loglevel error -i voice/l{i}.mp3 -ar 24000 voice/f{i}.wav',shell=True,check=True)
    y,sr=sf.read(f'voice/f{i}.wav');h=sr//30;n=len(y)//h;f=y[:n*h].reshape(n,h);r=np.sqrt((f**2).mean(1));r=r/np.percentile(r,95);S=np.abs(np.fft.rfft(f*np.hanning(h),axis=1));fr=np.fft.rfftfreq(h,1/sr);lo=S[:,(fr>200)&(fr<900)].sum(1);hi=S[:,(fr>1500)&(fr<3500)].sum(1);rd=np.clip(lo/(lo+hi*1.6+1e-6),0,1)
    out.append({'t':t,'d':round(len(y)/sr,2),'o':np.round(np.clip(r,0,1),2).tolist(),'r':np.round(rd,2).tolist(),'a':base64.b64encode(open(f'voice/l{i}.mp3','rb').read()).decode()});print(t,out[-1]['d'],len(out[-1]['a']))
json.dump(out,open('voice.json','w'))
