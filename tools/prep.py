# 포스터 블러 배경(bgblur.jpg) 생성 + avatar.png가 있으면 배경 제거(avatar_cut.png). 크기 출력.
import os
from PIL import Image, ImageFilter
if os.path.exists('avatar.png'):
    from rembg import remove, new_session
    import numpy as np
    o=remove(Image.open('avatar.png'),session=new_session('isnet-general-use'))
    a=np.array(o); a[...,3][a[...,3]<40]=0; o=Image.fromarray(a); o=o.crop(o.getbbox()); o.save('avatar_cut.png')
im=Image.open('meal.png').convert('RGB')
W,H=1920,1080; s=W/im.width; b=im.resize((W,int(im.height*s))); y=max(0,(b.height-H)//2); b=b.crop((0,y,W,y+H))
b.filter(ImageFilter.GaussianBlur(40)).point(lambda v:int(v*0.75)).save('bgblur.jpg',quality=88)
print('IMG',im.size,'AVATAR',Image.open('avatar_cut.png').size)
