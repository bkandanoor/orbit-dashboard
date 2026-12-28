# Run from a folder that has out/screenshots/screenshot_1.png
from PIL import Image,ImageDraw,ImageFont
face=Image.open("out/screenshots/screenshot_1.png").convert("RGBA")
def circle(im,s):
    im=im.resize((s,s),Image.LANCZOS); m=Image.new("L",(s*4,s*4),0); ImageDraw.Draw(m).ellipse((0,0,s*4,s*4),fill=255)
    im.putalpha(m.resize((s,s),Image.LANCZOS)); return im
icon=Image.new("RGBA",(512,512),"#000000"); icon.alpha_composite(circle(face,512)); icon.save("out/icon_512.png")
g=Image.new("RGBA",(1024,500),"#0b1220"); g.alpha_composite(circle(face,440),(540,30))
d=ImageDraw.Draw(g); import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","res","font","inter_%s.otf")
d.text((60,150),"Orbit\nDashboard",font=ImageFont.truetype(F%"bold",76),fill="#f8fafc",spacing=8)
d.text((62,356),"Weather, activity and shortcuts\nat a glance",font=ImageFont.truetype(F%"semi",26),fill="#22d3ee",spacing=8)
g.convert("RGB").save("out/feature_1024x500.png")
