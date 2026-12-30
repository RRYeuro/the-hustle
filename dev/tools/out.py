from PIL import Image
import os
A='/home/claude/the-hustle/art/';t=0
for k in ['tank','slick','shade','val','country','lucky']:
  for i in range(21):
    a=Image.open(f'{k}_f{i}.png').resize((800,800),1);a.crop((0,0,800,500)).save(f'{A}h360_{k}_{i}.webp',quality=80,method=6);t+=os.path.getsize(f'{A}h360_{k}_{i}.webp')
  a.crop((0,500,800,800)).save(f'{A}h360_{k}_b.webp',quality=82,method=6);t+=os.path.getsize(f'{A}h360_{k}_b.webp')
print(t/1e6)
