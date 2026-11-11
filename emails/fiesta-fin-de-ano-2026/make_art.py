from PIL import Image, ImageDraw, ImageFont
SRC='/tmp/claude-0/-home-user-project-cx-claude-design/8f22385d-20b2-596e-8fc7-04c0f3cf3bad/images/1.png'
F='fonts/package/files/archivo-black-latin-400-normal.woff'
BG=(34,48,93); CX,CY,R=790,745,349
im=Image.open(SRC).convert('RGB'); px=im.load()
# borra «SAVE THE DATE» y el subtítulo rojo sin tocar el anillo ni las estrellas
for y in range(125,470):
    for x in range(60,720):
        if (x-CX)**2+(y-CY)**2 > R*R: px[x,y]=BG
d=ImageDraw.Draw(im); f=ImageFont.truetype(F,110)
capt=d.textbbox((0,0),"H",font=f)[1]
for i,t in enumerate(["FIESTA","FIN DE AÑO"]):
    d.text((72-d.textbbox((0,0),t,font=f)[0],141+i*134-capt),t,font=f,fill=(255,255,255))
im.save('fiesta-fin-de-ano-2026.png',optimize=True)
