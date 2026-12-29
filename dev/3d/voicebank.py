import json,subprocess,numpy as np,soundfile as sf,base64,os
from kokoro_onnx import Kokoro
E_=['greet','hustle','chase_warn','hit','payout','talk_open','talk_win','talk_fail']
L={'tank':["What's good? You made it out here.","I used to run this field. Now I run this block.","Watch that car. It came by twice already.","Ah! You just messed up.","That's money. Count it twice.","You need something, or you just standing here?","See? That's all you had to say.","Nah. We done here."],
'bodega':["Hey, my friend. Come in, come in.","Fresh coffee, cold drinks, no credit.","Police outside. Go out the back.","Hey! Not in my store!","Cash is always good here.","What you need, boss?","Okay, okay. For you, I do it.","No, no. Not today, my friend."],
'barber':["Come on in. You're next in the chair.","Everybody talks in here. I just listen.","Heads up, they're rolling down the block.","Yo! Watch the clippers!","Good looking on the tip.","So what's the word outside?","Alright, I got you.","Man, get out of my chair."],
'laundry':["Hi, baby. Machines on the left are open.","Everything comes out clean in here.","You better move. They're right outside.","Oh my Lord!","Well, look at you with all that change.","What's on your mind, sugar?","Alright now. I believe you.","Mm mm. Try that on somebody else."],
'pawn':["You buying, selling, or crying?","Everything in here got a story. I don't ask.","Put that away. Somebody's coming.","Hey! Back up off the glass!","Pleasure doing business.","Let me see what you got.","Fine. You got a deal.","That's fake, and so are you."],
'chicken':["Welcome to Crispy Coop. What you want?","Two piece and a drink. Best deal on the block.","Uh oh. You better run!","Ow! I'm telling my manager!","Keep the change? For real? Thank you!","You ordering or just looking?","Okay, okay, I got you a extra wing.","Next in line, please."],
'npc':["What's up?","You from around here?","Yo, they coming! Go!","Ah! What's wrong with you?","Bet. Appreciate it.","Do I know you?","Alright, that's fair.","Leave me alone, man."]}
k=Kokoro('voice/k.onnx','voice/v.bin');g=k.get_voice_style
V={'tank':(g('am_onyx')*.6+g('am_fenrir')*.4,.98,.93),'bodega':(g('am_michael')*.6+g('em_alex')*.4,1.05,1.),'barber':(g('am_eric'),1.05,1.),'laundry':(g('af_bella')*.5+g('af_kore')*.5,.95,.95),'pawn':(g('am_adam')*.7+g('am_onyx')*.3,.95,.9),'chicken':(g('af_nova')*.6+g('af_sky')*.4,1.08,1.05),'npc':(g('am_liam')*.6+g('am_puck')*.4,1.05,1.)}
os.makedirs('voices',exist_ok=True);tot=0;ds=[]
for s,l in L.items():
    v,sp,p=V[s]
    for e,t in zip(E_,l):
        x,sr=k.create(t,voice=v,speed=sp,lang='en-us');w=np.flatnonzero(np.abs(x)>.01);x=x[max(0,w[0]-400):w[-1]+2400];x=x/np.abs(x).max()*.9;sf.write('voice/t.wav',x,sr);f=f'voices/{s}_{e}_1.mp3'
        subprocess.run(f'ffmpeg -y -loglevel error -i voice/t.wav -af "asetrate={sr}*{p},aresample=24000,atempo={1/p**.6:.3f}" -ac 1 -b:a 48k {f}',shell=True,check=True);tot+=os.path.getsize(f);ds.append(len(x)/sr)
        if len(x)/sr<.35 or len(x)/sr>5:print('odd length',f,len(x)/sr)
s=open('voices.js').read().replace('__LINES__',json.dumps({a:{e:[t] for e,t in zip(E_,l)} for a,l in L.items()},indent=1));open('voices.js','w').write(s)
json.dump({f'tank_{e}_1.mp3':base64.b64encode(open(f'voices/tank_{e}_1.mp3','rb').read()).decode() for e in E_},open('voice.json','w'));print(len(ds),'clips',tot//1024,'KB')
