# Pictures for every choice in the Customize screen (shown by the phone and watch editors)
import os, re, cairosvg, xml.etree.ElementTree as ET
g={}; exec(open("gen.py").read(), g)
src=open("render.py").read()
r={}; exec(src[:src.index("svg=f'<svg")], r)
os.makedirs("res/drawable-nodpi", exist_ok=True)
def save(name, body, view="0 0 96 96"):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="{view}">{body}</svg>'
    cairosvg.svg2png(bytestring=s.encode(), write_to=f"res/drawable-nodpi/{name}.png")
def word(name, t, col="#F8FAFC", bg="#1E293B", fam="Inter", wt=800):
    size={1:50,2:44,3:32,4:28}.get(len(t),24)
    save(name, f'<circle cx="48" cy="48" r="47" fill="{bg}"/><text x="48" y="{48+size*.36}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{col}" text-anchor="middle">{t}</text>')
def app(name, kind, col):
    col=r["col"](col.replace("[CONFIGURATION.theme.0]","#FF22D3EE").replace("[CONFIGURATION.theme.1]","#FFFBBF24"))[0]
    body=r["draw"](ET.fromstring("<Scene>"+g["icon"](kind,500,500,col,46)+"</Scene>"))
    save(name, body, "452 452 96 96")
for k,(label,target,col) in g["PRESETS"].items(): app("ic_"+k, k, col or g["ACC"])
for k,label,target,col,ic in g["BTN"]: app("ic_"+k, ic, col)
word("ic_bold","12",wt=800); word("ic_thin","12",wt=200); word("ic_serif","12",fam="DejaVu Serif",wt=400); word("ic_mono","12",fam="DejaVu Sans Mono",wt=400)
word("ic_white","12"); word("ic_main","12","#22D3EE"); word("ic_accent","12","#FBBF24")
word("ic_off","OFF","#94A3B8"); word("ic_on","ON","#06121A","#34D399")
word("ic_bigclock","9:20"); word("ic_alldata","ALL")
for k,t in zip([c[0] for c in g["CITIES"]],["CHE","DXB","SIN","TYO","UTC"]): word("ic_"+k,t)
word("ic_auto","GPS","#06121A","#34D399")
for k,t in g["CODES"].items(): word("ic_"+k,t)
