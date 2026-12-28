# Preview renderer for the subset of Watch Face Format used here
import re,math,base64,sys,cairosvg,xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
root=ET.parse("res/raw/watchface.xml").getroot()
conf={c.get("id"):c.get("defaultValue") for c in root.find("UserConfigurations")}
colors={o.get("id"):o.get("colors").split() for o in root.find("UserConfigurations/ColorConfiguration")}
amb="--ambient" in sys.argv
for a in sys.argv[1:]:
    if "=" in a: k,v=a.split("="); conf[k]=v
D={"BATTERY_PERCENT":86,"STEP_COUNT":6482,"STEP_PERCENT":65,"HEART_RATE":72,"DAY":27,"TIMEZONE_ABB":"CST","YEAR":2026,"DAY_OF_WEEK_S":"Sun","MONTH_S":"Dec","DAY_OF_WEEK":1,
   "HOUR_0_23":9,"DAY_OF_YEAR":361,"MINUTE":20,"TIMEZONE_OFFSET_DST":-6,"UNREAD_NOTIFICATION_COUNT":3,"WEATHER.TEMPERATURE":54,"WEATHER.IS_AVAILABLE":True}
for d,(hi,lo,c) in enumerate([(58,41,8),(52,38,2),(61,44,14)]):
    D.update({f"WEATHER.DAYS.{d}.IS_AVAILABLE":True,f"WEATHER.DAYS.{d}.TEMPERATURE_HIGH":hi,f"WEATHER.DAYS.{d}.TEMPERATURE_LOW":lo,f"WEATHER.DAYS.{d}.CONDITION_DAY":c})
def ev(e):
    for i,(k,v) in enumerate(conf.items()):
        e=e.replace(f"[CONFIGURATION.{k}]",str(v))
    e=re.sub(r"\[([A-Z0-9_.]+)\]",lambda m:repr(D[m.group(1)]),e)
    m=re.fullmatch(r"(.*?)\?(.*):(.*)",e)
    if m: return ev(m[2]) if ev(m[1]) else ev(m[3])
    e=e.replace("&&"," and ").replace("||"," or ")
    return eval(e.strip(),{"sin":math.sin,"cos":math.cos,"tan":math.tan,"acos":math.acos,"deg":math.degrees,"rad":math.radians,"floor":math.floor,"round":round,"textLength":len,"clamp":lambda x,a,b:max(a,min(b,x))})
def col(c):
    m=re.match(r"\[CONFIGURATION\.theme\.(\d)\]",c)
    if m: c=colors[conf["theme"]][int(m[1])]
    if len(c)==9: return "#"+c[3:], int(c[1:3],16)/255
    return c,1
def paint(el,kind):
    s=el.find("Fill")
    if s is not None:
        c,a=col(s.get("color")); return f'fill="{c}" fill-opacity="{a}"'
    s=el.find("Stroke"); c,a=col(s.get("color"))
    return f'fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{s.get("thickness")}" stroke-linecap="round"'
def f(el,k,d=0): return float(el.get(k,d))
FAM={"inter_light":("Inter",200),"inter_semi":("Inter",600),"inter_bold":("Inter",800),"serif":("DejaVu Serif",400),"mono":("DejaVu Sans Mono",400)}
def words(s,x,y,w,h,align,font):
    fam,wt=FAM[font.get("family")]; c,a=col(font.get("color")); sz=f(font,"size")
    tx={"CENTER":x+w/2,"START":x,"END":x+w}[align]; an={"CENTER":"middle","START":"start","END":"end"}[align]
    return f'<text x="{tx}" y="{y+h/2+sz*.36}" font-family="{fam}" font-weight="{wt}" font-size="{sz}" fill="{c}" fill-opacity="{a}" text-anchor="{an}">{escape(s)}</text>'
def kids(el): return "".join(draw(c) for c in el)
def draw(e):
    t=e.tag
    if t in("Scene",): return kids(e)
    if t in("Group","ComplicationSlot"):
        alpha=f(e,"alpha",255); dx,dy,w=f(e,"x"),f(e,"y"),None
        for v in e.findall("Variant"):
            if amb and v.get("target")=="alpha": alpha=ev(v.get("value"))
        for tr in e.findall("Transform"):
            val=ev(tr.get("value"))
            if tr.get("target")=="alpha": alpha=val
            if tr.get("target")=="x": dx=val
        if alpha==0: return ""
        if t=="ComplicationSlot":
            want="EMPTY"
            side={"9":"right","10":"left"}.get(e.get("slotId"))
            if side and side in conf:
                title,val=conf[side].split(":"); want="RANGED_VALUE"
                D.update({"COMPLICATION.TITLE":title,"COMPLICATION.TEXT":val,"COMPLICATION.RANGED_VALUE_VALUE":float(val.strip("%")),"COMPLICATION.RANGED_VALUE_MIN":0,"COMPLICATION.RANGED_VALUE_MAX":100})
            if e.get("slotId")=="1" and "cal" in conf:
                want="SHORT_TEXT"; D["COMPLICATION.TEXT"]=conf["cal"]
            comp=[c for c in e.findall("Complication") if c.get("type")==want]
            if e.get("slotId")=="7" and "sun" in conf:
                D["COMPLICATION.TEXT"]=conf["sun"]; comp=[c for c in e.findall("Complication") if c.get("type")=="SHORT_TEXT"]
            inner=kids(comp[0]) if comp else ""
        else: inner="".join(draw(c) for c in e if c.tag not in("Variant","Transform","Launch"))
        return f'<g transform="translate({dx},{dy})" opacity="{alpha/255}">{inner}</g>'
    if t=="Condition":
        ex={x.get("name"):x.text for x in e.find("Expressions")}
        for c in e.findall("Compare"):
            if ev(ex[c.get("expression")]): return kids(c)
        d=e.find("Default"); return kids(d) if d is not None else ""
    if t in("ListConfiguration","BooleanConfiguration"):
        want=conf[e.get("id")]
        for o in e:
            if o.get("id")==want: return kids(o)
        return ""
    if t=="PartDraw":
        o=f'<g transform="translate({f(e,"x")},{f(e,"y")})">'
        for s in e:
            x,y,w,h=f(s,"x"),f(s,"y"),f(s,"width"),f(s,"height")
            for tr in s.findall("Transform"):
                if tr.get("target")=="width": w=ev(tr.get("value"))
            if s.tag=="Rectangle": o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {paint(s,t)}/>'
            if s.tag=="RoundRectangle": o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{s.get("cornerRadiusX")}" {paint(s,t)}/>'
            if s.tag=="Ellipse": o+=f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" {paint(s,t)}/>'
            if s.tag=="Line": o+=f'<line x1="{s.get("startX")}" y1="{s.get("startY")}" x2="{s.get("endX")}" y2="{s.get("endY")}" {paint(s,t)}/>'
            if s.tag=="Arc":
                cx,cy,rx,ry=f(s,"centerX"),f(s,"centerY"),w/2,h/2; a0,a1=f(s,"startAngle"),f(s,"endAngle")
                cw=s.get("direction","CLOCKWISE")=="CLOCKWISE"
                sweep=(a1-a0)%360 if cw else (a0-a1)%360
                p=lambda a:(cx+rx*math.sin(math.radians(a)),cy-ry*math.cos(math.radians(a)))
                (x0,y0),(x1,y1)=p(a0),p(a1)
                o+=f'<path d="M{x0} {y0}A{rx} {ry} 0 {int(sweep>180)} {int(cw)} {x1} {y1}" {paint(s,t)}/>'
        return o+"</g>"
    if t=="PartText":
        tc=e.find("TextCircular")
        if tc is not None:
            font=tc.find("Font"); tp=font.find("Template")
            s=font.text if tp is None else (tp.text or "") % tuple(ev(p.get("expression")) for p in tp.findall("Parameter"))
            fam,wt=FAM[font.get("family")]; c,al=col(font.get("color")); sz=f(font,"size"); R=f(tc,"width")/2
            cx,cy=f(tc,"centerX"),f(tc,"centerY"); a0,a1=f(tc,"startAngle"),f(tc,"endAngle"); mid=(a0+a1)/2
            out_=""
            # per-glyph placement, counter-clockwise, baseline on the circle
            from PIL import ImageFont
            ft=ImageFont.truetype(__import__("glob").glob("res/font/inter_bold.*")[0],int(sz)); tot=ft.getlength(s); run=0
            for ch in s:
                w_=ft.getlength(ch); an=mid+math.degrees((tot/2-run-w_/2)/R); run+=w_
                px,py=cx+R*math.sin(math.radians(an)),cy-R*math.cos(math.radians(an))
                out_+=f'<text transform="translate({px},{py}) rotate({an-180})" font-family="{fam}" font-weight="{wt}" font-size="{sz}" fill="{c}" fill-opacity="{al}" text-anchor="middle">{escape(ch)}</text>'
            return out_
        tx=e.find("Text"); font=tx.find("Font"); tp=font.find("Template")
        if tp is None: s=font.text
        else:
            vals=[ev(p.get("expression")) for p in tp.findall("Parameter")]
            s=tp.text % tuple(vals)
        return words(s,f(e,"x"),f(e,"y"),f(e,"width"),f(e,"height"),tx.get("align"),font)
    if t=="DigitalClock":
        for v in e.findall("Variant"):
            if amb and not ev(v.get("value")): return ""
        tt=e.find("TimeText"); s={"hh:mm":"9:20","ss":"36"}[tt.get("format")]
        return words(s,f(e,"x"),f(e,"y"),f(e,"width"),f(e,"height"),tt.get("align"),tt.find("Font"))
    return ""
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000"><defs><clipPath id="c"><circle cx="500" cy="500" r="500"/></clipPath></defs><g clip-path="url(#c)"><rect width="1000" height="1000" fill="#000"/>{draw(root.find("Scene"))}</g></svg>'
out=[a for a in sys.argv[1:] if a.endswith(".png")][0]
size=450 if "preview" in out else 1000
cairosvg.svg2png(bytestring=svg.encode(),write_to=out,output_width=size,output_height=size)
