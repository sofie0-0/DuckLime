from PIL import Image, ImageDraw
from pathlib import Path
out=Path('public/art')
out.mkdir(exist_ok=True,parents=True)
INK='#302344'
def save(im,name,scale=3):
    im.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST).save(out/(name+'.png'),optimize=True)
def sprite(name,paint,size=(48,48)):
    im=Image.new('RGBA',size);d=ImageDraw.Draw(im)
    def rect(x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def poly(points,c,outline=None):d.polygon(points,fill=c,outline=outline)
    paint(rect,poly,d)
    save(im,name,4)
def duck(r,p,d):
    # block silhouette outline, body, cheek and beak
    p([(8,20),(8,13),(12,13),(12,7),(17,7),(17,4),(29,4),(29,7),(34,7),(34,12),(37,12),(37,25),(40,25),(40,36),(36,36),(36,40),(13,40),(13,36),(7,36),(7,31),(4,31),(4,25),(8,25)],INK)
    p([(11,20),(11,14),(15,14),(15,9),(19,9),(19,7),(27,7),(27,10),(31,10),(31,14),(34,14),(34,25),(37,28),(37,34),(33,37),(15,37),(15,33),(10,33),(10,29),(7,29),(7,26),(12,26)],'#fffdf1')
    r(12,28,4,5,'#d8c5ff');r(15,33,14,4,'#e9ddff');r(20,16,3,4,INK);r(29,16,3,4,INK)
    r(23,20,8,5,'#e79b3e');r(23,19,8,3,'#ffc45b');r(14,21,5,3,'#f6b9c9')
    r(15,39,7,4,'#f3a748');r(28,39,7,4,'#f3a748')
    # lightstick
    r(36,22,4,16,INK);r(37,23,2,14,'#a78bfa')
    p([(32,14),(32,9),(35,9),(35,6),(41,6),(41,9),(44,9),(44,16),(41,16),(41,19),(35,19),(35,16),(32,16)],INK)
    p([(34,10),(36,8),(40,8),(42,10),(42,15),(40,17),(36,17),(34,15)],'#c7f94b')
    r(35,10,2,2,'#fff');r(38,15,3,2,'#85b62d')
    r(39,28,4,4,'#fffdf1')
sprite('duck',duck)
def lime(r,p,d):
    p([(9,17),(13,17),(13,11),(19,11),(19,7),(33,7),(33,10),(39,10),(39,16),(43,16),(43,31),(39,31),(39,37),(33,37),(33,41),(18,41),(18,37),(12,37),(12,31),(8,31),(8,19)],INK)
    p([(12,18),(16,18),(16,13),(21,13),(21,10),(32,10),(32,13),(37,13),(37,18),(40,18),(40,30),(36,30),(36,35),(31,35),(31,38),(20,38),(20,35),(15,35),(15,30),(11,30)],'#a5d83f')
    p([(16,19),(20,13),(31,13),(36,18),(36,29),(31,34),(20,34),(15,29)],'#d8ff78')
    r(18,17,4,3,'#efffbc');r(20,22,3,4,INK);r(30,22,3,4,INK);r(24,28,5,2,INK);r(16,27,3,2,'#f7b7ad');r(34,27,3,2,'#f7b7ad')
    p([(24,9),(23,4),(29,2),(35,3),(30,8)],INK);p([(26,7),(26,5),(32,4),(29,7)],'#80aa28')
sprite('lime',lime)
def card(r,p,d):
    r(10,4,28,41,INK);r(12,6,24,37,'#fff9ff');r(15,9,18,25,'#c7b3f8');r(15,9,18,6,'#e9ddff')
    r(19,14,10,8,'#513e68');r(20,17,8,9,'#f4cbaf');r(18,24,12,9,'#9c7ed9');r(21,27,6,4,'#e9e0ff');r(16,37,16,2,'#bda7ed')
    r(29,8,2,6,'#fff');r(27,10,6,2,'#fff')
sprite('card',card)
def cd(r,p,d):
    p([(15,5),(33,5),(33,8),(40,8),(40,15),(43,15),(43,33),(40,33),(40,40),(33,40),(33,43),(15,43),(15,40),(8,40),(8,33),(5,33),(5,15),(8,15),(8,8),(15,8)],INK)
    p([(15,8),(33,8),(33,11),(37,11),(37,16),(40,16),(40,32),(37,32),(37,37),(32,37),(32,40),(16,40),(16,37),(11,37),(11,32),(8,32),(8,16),(11,16),(11,11),(15,11)],'#d8c5ff')
    p([(13,14),(21,10),(28,10),(21,22),(11,30),(10,23)],'#f5ddff')
    p([(24,26),(39,16),(39,27),(30,39),(21,39)],'#d1f880')
    r(20,20,8,8,INK);r(22,22,4,4,'#fff')
sprite('cd',cd)
def light(r,p,d):
    r(21,23,7,22,INK);r(23,24,3,20,'#a78bfa');r(24,33,2,7,'#e7d9ff')
    p([(14,10),(18,10),(18,5),(29,5),(29,10),(34,10),(34,22),(30,22),(30,25),(18,25),(18,22),(14,22)],INK)
    p([(16,12),(20,12),(20,7),(27,7),(27,12),(32,12),(32,20),(28,20),(28,23),(20,23),(20,20),(16,20)],'#c7f94b')
    r(19,14,3,4,'#fff');r(27,17,3,3,'#83bc35')
sprite('lightstick',light)
def sofa(r,p,d):
    r(4,13,40,26,INK);r(9,11,30,20,INK);r(11,13,26,15,'#dbbbfa');r(4,21,40,21,INK);r(7,23,34,15,'#a78bfa');r(11,26,26,7,'#e5d0ff');r(7,36,34,4,'#7254b3');r(8,41,5,4,INK);r(35,41,5,4,INK);r(23,14,2,10,'#aa90d7');r(8,24,5,8,'#d8c5ff');r(35,24,5,8,'#d8c5ff')
sprite('sofa',sofa)
def gift(r,p,d):
    r(8,18,32,26,INK);r(11,20,26,21,'#d8c5ff');r(5,13,38,9,INK);r(8,15,32,5,'#a78bfa');r(21,15,6,26,'#c7f94b')
    p([(23,15),(13,13),(10,8),(13,4),(18,4),(24,10),(30,4),(35,4),(38,8),(35,13),(25,15)],INK)
    p([(22,12),(14,10),(13,7),(18,7)],'#c7f94b');p([(26,12),(30,7),(35,7),(34,10)],'#c7f94b')
sprite('gift',gift)
def ad(r,p,d):
    r(4,8,40,30,INK);r(7,11,34,24,'#f7f1ff');r(9,13,30,20,'#a78bfa')
    p([(20,16),(20,30),(32,23)],'#fff');r(19,38,10,4,INK);r(13,42,22,3,INK);r(35,6,3,3,'#c7f94b')
sprite('ad',ad)
def expand(r,p,d):
    r(6,6,36,36,INK);r(9,9,30,30,'#eadcff');r(11,11,12,12,'#a78bfa');r(24,24,13,13,'#c7f94b');r(12,29,9,2,INK);r(12,22,2,9,INK);r(29,12,8,2,INK);r(35,12,2,9,INK);p([(13,31),(13,26),(18,31)],INK);p([(35,12),(30,12),(35,17)],INK)
sprite('expand',expand)
def bag(r,p,d):
    r(14,7,20,15,INK);r(17,10,14,10,'#e5d1ff');r(19,12,10,8,'#fff');p([(8,18),(40,18),(43,40),(39,44),(9,44),(5,40)],INK);p([(10,20),(38,20),(40,39),(37,41),(11,41),(8,39)],'#b5e94b');r(13,24,22,13,'#f5f0ff');r(15,26,6,8,'#a78bfa');r(24,26,8,8,'#f6b9c9')
sprite('bag',bag)

def headphones(r,p,d):
    p([(8,29),(8,16),(13,16),(13,10),(19,10),(19,6),(29,6),(29,10),(35,10),(35,16),(40,16),(40,29),(43,29),(43,39),(38,39),(38,43),(29,43),(29,26),(35,26),(35,18),(30,18),(30,13),(18,13),(18,18),(13,18),(13,26),(19,26),(19,43),(10,43),(10,39),(5,39),(5,29)],INK)
    r(10,17,4,13,'#a78bfa');r(14,12,5,6,'#d8c5ff');r(19,8,10,6,'#d8c5ff');r(29,12,5,6,'#d8c5ff');r(34,17,4,13,'#a78bfa')
    r(8,31,8,7,'#c7f94b');r(11,28,5,13,'#d8c5ff');r(32,28,5,13,'#d8c5ff');r(37,31,4,7,'#c7f94b')
sprite('headphones',headphones)

# original isometric room illustration, rendered at native pixel resolution
def make_room(name,wall1,wall2,bed,rug):
    im=Image.new('RGBA',(440,340));d=ImageDraw.Draw(im)
    def q(x,y,z=0):return (round(220+x-y),round(127+(x+y)*.50-z))
    def surf(pts,fill,outline=INK):d.polygon([q(*p) for p in pts],fill=fill,outline=outline)
    def line(pts,color=INK,width=1):d.line([q(*p) for p in pts],fill=color,width=width)
    def floor(x,y,w,h,c,z=0,ol=INK):surf([(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z)],c,ol)
    def box(x,y,w,h,z,high,top,front,left):
        a=z+high
        surf([(x,y+h,z),(x+w,y+h,z),(x+w,y+h,a),(x,y+h,a)],front)
        surf([(x+w,y,z),(x+w,y+h,z),(x+w,y+h,a),(x+w,y,a)],left)
        floor(x,y,w,h,top,a)
    def wall_x(y,z,w,h,c,ol=INK):surf([(0,y,z),(0,y+w,z),(0,y+w,z+h),(0,y,z+h)],c,ol)
    def wall_y(x,z,w,h,c,ol=INK):surf([(x,0,z),(x+w,0,z),(x+w,0,z+h),(x,0,z+h)],c,ol)
    # chassis shadow and room
    d.polygon([q(-2,-2,-12),q(174,-2,-12),q(174,174,-12),q(-2,174,-12)],fill='#d0bde6')
    box(0,0,170,170,-7,7,'#f8e9e9','#b4a0d5','#927eb8')
    for x in range(0,170,17):
      for y in range(0,170,17):
        floor(x,y,17,17,('#f9eee9' if (x//17+y//17)%2==0 else '#e6dbf3'),0,None)
    # two room walls
    wall_x(0,0,170,106,wall1);wall_y(0,0,170,106,wall2)
    for i in range(0,170,17):
      line([(0,i,9),(0,i,99)],'#ffffff');line([(i,0,9),(i,0,99)],'#f6efff')
    wall_x(0,0,170,8,'#a68ccc');wall_y(0,0,170,8,'#a68ccc')
    # crown trim
    wall_x(0,100,170,6,'#f5eaff');wall_y(0,100,170,6,'#f5eaff')
    # left wall window and curtains
    wall_x(18,47,57,48,'#fff9f4');wall_x(22,51,49,40,'#acc8f1')
    wall_x(22,68,49,3,'#f5eaff',None);wall_x(45,51,3,40,'#f5eaff',None)
    wall_x(25,75,12,4,'#e9f5ff',None);wall_x(51,56,13,5,'#e9f5ff',None)
    wall_x(15,44,11,53,'#b8a2e4');wall_x(68,44,11,53,'#b8a2e4');wall_x(15,91,64,6,'#d6c5ff')
    # poster with original abstract idol-like art and stars
    wall_y(14,48,38,47,'#fff5f7');wall_y(17,52,32,39,'#c0a7ff')
    wall_y(23,78,17,9,'#72568b',None);wall_y(25,69,13,12,'#ffd5bc',None);wall_y(22,58,19,12,'#887ab0',None);wall_y(19,55,28,3,'#fff9f5',None)
    wall_y(61,65,21,27,'#fdf7ff');wall_y(64,68,15,21,'#e5a6ce')
    wall_y(67,76,9,9,'#644e84',None);wall_y(68,72,7,8,'#f6cbab',None)
    # photocard grid on wall
    for i in range(3):
      for j in range(2):
        x=92+i*15;z=65+j*19
        wall_y(x,z,12,16,'#fffdf5')
        wall_y(x+2,z+4,8,10,['#b69ce3','#afd7e7','#eaaacb'][(i+j)%3],None)
        wall_y(x+4,z+8,4,4,'#806198',None);wall_y(x+4,z+5,4,4,'#eec7ab',None)
    # wall ribbons
    for y,z in [(99,80),(115,93),(135,69),(149,90)]:
        wall_x(y,z,3,11,'#fff5ff',None);wall_x(y-4,z+4,11,3,'#fff5ff',None)
    # shelves on right: album and records
    box(83,5,77,22,0,40,'#faf0f5','#e6d8f6','#aa91d4')
    for i in range(3):
       box(86+i*24,8,20,18,0,18,'#eddbf8','#d3bce9','#a78dcc')
       for j in range(3):box(88+i*24+j*6,8,4,12,19,16,['#f8bcce','#c7f94b','#b1a1e7'][j],'#eaddf6','#8c75bd')
    # shelf top lightstick, figures, album covers
    box(91,11,13,13,40,3,'#cfc3ff','#9e84db','#9479c9')
    box(96,16,3,3,43,17,'#f5f0ff','#a78bfa','#7657c2')
    box(93,13,9,9,60,9,'#d8ff7c','#c7f94b','#9dc63a')
    for i in range(2):
       box(122+i*17,11,11,11,40,4,'#d6c5ff','#bba5e5','#a995cf')
       box(125+i*17,14,5,5,44,9,'#f0d4c6','#f6c4b3','#c397b1')
       box(123+i*17,12,9,9,53,7,'#655087','#8871a8','#594773')
    # bedside little table and duck light
    box(5,43,27,27,0,24,'#fff0f5','#c8afe5','#ab91d0')
    box(12,51,13,13,24,3,'#d6c1f2','#ab97da','#9c82be')
    box(14,53,10,10,27,9,'#fffdf4','#f1e7f5','#d9c1ed')
    box(17,54,6,6,36,6,'#fffdf4','#f9f0ee','#dbc7ec')
    box(18,59,6,3,33,3,'#ffc566','#e7a44c','#bf8736')
    # bed on left (long direction y)
    box(9,85,58,70,0,12,'#f7effa','#c3a8e1','#a790ce')
    box(9,84,58,60,12,9,'#fff7f5','#f0dffa','#c9acd8')
    box(9,113,58,42,19,5,bed,bed,'#a78bdb')
    # duvet seam
    line([(14,145,25),(62,145,25)],'#fff7ff',2)
    box(15,88,43,15,21,5,'#fffdf8','#e7d9f4','#d3b9e6')
    box(8,79,60,7,0,35,'#e9d6f6','#cab2e6','#a58bc8')
    # bed throw
    floor(42,127,22,28,'#c7f94b',25)
    # rug
    for x in range(78,143,5):
      for y in range(82,144,5):
         if ((x-110)/34)**2+((y-113)/32)**2<1:
           floor(x,y,5,5,rug,0,None)
    # fabric border
    for x in range(81,142,5):
      for y in range(83,143,5):
       t=((x-110)/31)**2+((y-113)/30)**2
       if .78<t<1.00:floor(x,y,5,5,'#fff4ff',0,None)
    # desk and computer at right side near back
    box(110,44,51,33,0,5,'#ddd0ed','#a68fc6','#987fba')
    for x,y in [(113,47),(153,68),(113,69),(153,47)]:box(x,y,5,5,0,31,'#c5b1e5','#b5a0d4','#8d75b8')
    box(110,44,51,33,31,5,'#fff6fa','#e4cfea','#b79dce')
    box(124,49,23,16,36,3,'#dadafd','#a68bcf','#9179bb')
    box(129,54,12,7,39,4,'#e8dcff','#b39cdd','#9179ba')
    box(120,49,31,5,43,23,'#f3e4ff','#b29adb','#8e76b6')
    # screen plane front (y=54) vibrant
    surf([(123,54,47),(148,54,47),(148,54,63),(123,54,63)],'#46365b')
    surf([(125,54,50),(146,54,50),(146,54,60),(125,54,60)],'#d0f580',None)
    line([(127,54,54),(133,54,54)],'#fff',2);line([(127,54,51),(141,54,51)],'#fff',1)
    box(127,64,18,7,36,2,'#dfd2ee','#b5a1d1','#927cba')
    box(149,66,6,6,36,2,'#f6d3ea','#ddbad9','#bfa3d1')
    # chair
    box(119,89,20,20,0,15,'#c7f94b','#a7d64c','#83ac3b')
    box(119,103,20,5,15,24,'#e1ff8d','#badd63','#9ebe4a')
    # bag by bed
    box(76,155,21,13,0,25,'#c7f94b','#b3d95b','#87b445')
    box(80,157,12,8,25,3,'#e9ffb4','#b5dd62','#8fb54b')
    surf([(79,168,5),(94,168,5),(94,168,17),(79,168,17)],'#fbf1fd')
    for i,c in enumerate(['#b7a2e6','#f0a9cb','#abd7e5']):
       surf([(80+i*4,168,7),(83+i*4,168,7),(83+i*4,168,14),(80+i*4,168,14)],c,None)
    # clock detail and small sparkle pixels around room
    for x,y in [(47,38),(395,72),(30,220),(396,218),(222,14)]:
       d.rectangle((x-1,y-6,x+1,y+6),fill='#fff5ef');d.rectangle((x-6,y-1,x+6,y+1),fill='#fff5ef')
    save(im,name,2)
make_room('room-lavender','#d8c5ff','#e9ddff','#bd9ce9','#b8a0e9')
make_room('room-lime','#d9edbd','#edf7d9','#c6e68b','#adc876')
make_room('room-pink','#f1c8e2','#f9dfed','#edb4d2','#e1accb')
