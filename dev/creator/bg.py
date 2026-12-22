from PIL import Image,ImageFilter
im=Image.open('/home/claude/the-hustle/dev/main-characters-reference.jpg').convert('RGB').crop((800,400,1200,800))
a=im.crop((0,0,112,205)).resize((330,600),Image.LANCZOS);b=im.crop((262,0,400,205)).resize((330,600),Image.LANCZOS)
o=Image.new('RGB',(600,600));o.paste(a,(0,0));m=Image.new('L',(330,600),255)
for x in range(60):m.paste(int(x/60*255),(x,0,x+1,600))
o.paste(b,(270,0),m);o=o.filter(ImageFilter.GaussianBlur(4));o.save('bg.webp',quality=80);print(o.size)
