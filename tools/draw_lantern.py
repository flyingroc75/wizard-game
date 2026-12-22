# Regenerates the Floating Lantern sprite (40x48, native game resolution).
# Design: Stone Golem Lantern (Roy's pick "B") drawn pixel-by-pixel in a
# 16-bit palette: stone roof + cyan rune + moss, bronze rivet bands, side
# stone pillars, ONE big flame in a single open chamber (no centre divider),
# stone spike base. Run: python3 draw_lantern.py -> lantern-stone-native-40x48.png
from PIL import Image, ImageDraw

W,H = 40,48
img = Image.new('RGBA',(W,H),(0,0,0,0))
d = ImageDraw.Draw(img)
ST_L=(141,153,174); ST=(95,107,127); ST_D=(57,65,90)
BR_L=(224,164,88); BR=(176,122,58); BR_D=(110,74,34)
MOSS=(78,155,71); MOSS_L=(121,194,95)
CYAN=(55,224,216); CYAN_D=(24,160,158)
FL={'O':(255,123,36),'M':(255,166,43),'Y':(255,210,62),'C':(255,243,196)}
def R(x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1], fill=c)
def P(x,y,c): d.point((x,y), fill=c)

R(18,0,21,1,ST); R(14,2,25,3,ST); R(10,4,29,5,ST); R(6,6,33,7,ST); R(3,8,36,9,ST)
P(3,7,ST_L); P(36,7,ST_L)
for x in range(4,36): P(x,9,ST_D)
R(15,2,18,5,CYAN_D); P(16,3,CYAN); P(17,4,CYAN); P(16,5,CYAN)
for (x,y) in [(8,4),(26,3),(30,6),(12,6),(22,2)]: P(x,y,MOSS)
for (x,y) in [(9,4),(27,3),(31,6)]: P(x,y,MOSS_L)
for (x,y) in [(13,7),(24,8)]: P(x,y,ST_D)
R(5,10,34,12,BR); R(5,10,34,10,BR_L); R(5,12,34,12,BR_D)
for x in (8,15,22,29): P(x,11,BR_L)
R(5,13,10,36,ST); R(5,13,5,36,ST_D); R(10,13,10,36,ST_L)
R(29,13,34,36,ST); R(34,13,34,36,ST_D); R(29,13,29,36,ST_L)
for (x,y) in [(7,20),(32,26),(8,31)]: P(x,y,ST_D)
R(11,14,28,35,(40,26,54))
FLAME = [
"......O......","......O......",".....OM......",".....OM......",
".....OMO.....","....OMMO.....","....OMYO.....","...OMMYYO....",
"...OMMYYO....","..OMMMYYO....","..OMMMYYCO...",".OMMMMYYCO...",
".OMMMYYCCO...","OMMMMMYYCCO..","OMMMMMYYCCO..",".OMMMMYYCO...",
".OMMMMMMMYO..","OMMMMMMMMMMMO","OOOOOOOOOOOOO",
]
for r,row in enumerate(FLAME):
    row = row.ljust(13,'.')
    for c,ch in enumerate(row[:13]):
        if ch!='.': P(13+c, 16+r, FL[ch])
P(12,27,FL['O']); P(27,24,FL['O']); P(13,21,FL['M']); P(26,30,FL['M'])
R(5,37,34,39,BR); R(5,37,34,37,BR_L); R(5,39,34,39,BR_D)
for x in (8,15,22,29): P(x,38,BR_L)
R(7,40,32,41,ST); R(10,42,29,43,ST); R(13,44,26,45,ST_D)
R(18,46,21,46,ST); P(19,47,ST_D); P(20,47,ST_D)
for (x,y) in [(9,40),(30,40)]: P(x,y,MOSS)
img.save('lantern-stone-native-40x48.png')
print('wrote lantern-stone-native-40x48.png')
