import math
from xml.sax.saxutils import escape
MAIN="[CONFIGURATION.theme.0]"; ACC="[CONFIGURATION.theme.1]"
WH="#FFF8FAFC"; MU="#FF94A3B8"; GR="#FF34D399"; RD="#FFEF4444"; AM="#FFFBBF24"; OR="#FFFB923C"; PK="#FFFB7185"; VI="#FFA78BFA"; DARK="#FF06121A"; TRACK="#FF1E293B"
n=[0]
def nm(): n[0]+=1; return f"g{n[0]}"
AMB='<Variant mode="AMBIENT" target="alpha" value="0"/>'
def group(inner,x=0,y=0,w=1000,h=1000,extra="",attrs=""):
    return f'<Group name="{nm()}" x="{x}" y="{y}" width="{w}" height="{h}"{attrs}>{extra}{inner}</Group>'
ON="255"
def dimvar(cond): return f'<Variant mode="AMBIENT" target="alpha" value="({cond.replace("&","&amp;")}) ? {ON} : 0"/>'
def full(key): return dimvar(f"[CONFIGURATION.dimStyle] == 1 && [CONFIGURATION.{key}] == 1")  # "All data" dim screen
def hide(inner,key=None): return group(inner,extra=full(key) if key else AMB)
def tap(x,y,w,h,target):  # invisible tap area
    return f'<Group name="{nm()}" x="{x}" y="{y}" width="{w}" height="{h}"><Launch target="{target}"/><PartDraw x="0" y="0" width="{w}" height="{h}"><Rectangle x="0" y="0" width="{w}" height="{h}"><Fill color="#00000000"/></Rectangle></PartDraw></Group>'
def text(cx,y,w,s,size,color=WH,font="inter_semi",align="CENTER",params=()):
    x=cx-w/2 if align=="CENTER" else (cx if align=="START" else cx-w)
    size=round(size*(1.32 if size<=23 else 1.27 if size<=34 else 1.16))
    h=size*1.4
    body=escape(s)
    if params: body="<Template>"+body+"".join(f'<Parameter expression="{escape(p, {chr(34): "&quot;"})}"/>' for p in params)+"</Template>"
    return f'<PartText x="{x:.0f}" y="{y-h/2:.0f}" width="{w}" height="{h:.0f}"><Text align="{align}" ellipsis="TRUE"><Font family="{font}" size="{size}" color="{color}">{body}</Font></Text></PartText>'
def draw(shape): return f'<PartDraw x="0" y="0" width="1000" height="1000">{shape}</PartDraw>'
def stroke(c,w): return f'<Stroke color="{c}" thickness="{w}" cap="ROUND"/>'
def line(x1,y1,x2,y2,c,w): return draw(f'<Line startX="{x1}" startY="{y1}" endX="{x2}" endY="{y2}">{stroke(c,w)}</Line>')
def circle(x,y,r,fill): return draw(f'<Ellipse x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}"><Fill color="{fill}"/></Ellipse>')
def rrect(x,y,w,h,r,fill=None,st=None,sw=4):
    s=f'<Fill color="{fill}"/>' if fill else stroke(st,sw)
    return draw(f'<RoundRectangle x="{x}" y="{y}" width="{w}" height="{h}" cornerRadiusX="{r}" cornerRadiusY="{r}">{s}</RoundRectangle>')
def arc(cx,cy,rx,a0,a1,c,w,ry=None,direction="CLOCKWISE"):
    ry=ry or rx
    return draw(f'<Arc centerX="{cx}" centerY="{cy}" width="{2*rx}" height="{2*ry}" startAngle="{a0}" endAngle="{a1}" direction="{direction}">{stroke(c,w)}</Arc>')
def cond(exprs,cases,default=None):
    e="".join(f'<Expression name="{k}">{escape(v)}</Expression>' for k,v in exprs)
    c="".join(f'<Compare expression="{k}">{v}</Compare>' for k,v in cases)
    d=f"<Default>{default}</Default>" if default else ""
    return f"<Condition><Expressions>{e}</Expressions>{c}{d}</Condition>"

def lab(inner):  # shown only when "Show labels" is on
    return group(f'<BooleanConfiguration id="labels"><BooleanOption id="TRUE">{group(inner)}</BooleanOption><BooleanOption id="FALSE">{group("")}</BooleanOption></BooleanConfiguration>')
# ---------- icons (centre x,y) ----------
def icon(kind,x,y,col,r=36):
    o=circle(x,y,r,col); d=DARK
    if kind=="mic": o+=rrect(x-9,y-22,18,30,9,d)+arc(x,y-2,17,90,270,d,5)+line(x,y+15,x,y+23,d,5)
    if kind=="music": o+=line(x-7,y+12,x-7,y-16,d,5)+line(x-7,y-16,x+15,y-21,d,5)+line(x+15,y-21,x+15,y+7,d,5)+circle(x-13,y+13,8,d)+circle(x+9,y+9,8,d)
    if kind=="batt": o+=rrect(x-13,y-15,26,36,5,st=d,sw=5)+rrect(x-6,y-23,12,7,2,d)+rrect(x-7,y-1,14,15,2,d)
    if kind=="globe": o+=draw(f'<Ellipse x="{x-20}" y="{y-20}" width="40" height="40">{stroke(d,4)}</Ellipse>')+draw(f'<Ellipse x="{x-9}" y="{y-20}" width="18" height="40">{stroke(d,4)}</Ellipse>')+line(x-20,y,x+20,y,d,4)
    if kind=="chat": o+=rrect(x-20,y-17,40,29,11,d)+line(x-9,y+10,x-13,y+20,d,7)+line(x-13,y+20,x+1,y+10,d,7)+circle(x-9,y-3,3,col)+circle(x,y-3,3,col)+circle(x+9,y-3,3,col)
    if kind=="map": o+=circle(x,y-7,15,d)+line(x-11,y+2,x,y+20,d,7)+line(x+11,y+2,x,y+20,d,7)+line(x,y,x,y+14,d,11)+circle(x,y-7,6,col)
    if kind=="home": o+=line(x-21,y-2,x,y-20,d,6)+line(x,y-20,x+21,y-2,d,6)+rrect(x-15,y-4,30,23,3,d)+rrect(x-5,y+6,10,13,2,col)
    if kind=="phone": o+=rrect(x-12,y-21,24,42,6,d)+rrect(x-7,y-14,14,24,2,col)
    if kind=="alarm": o+=circle(x,y+2,18,d)+line(x,y+2,x,y-8,col,4)+line(x,y+2,x+9,y+2,col,4)+line(x-19,y-14,x-11,y-21,d,6)+line(x+19,y-14,x+11,y-21,d,6)
    if kind=="gear": o+=circle(x,y,15,d)+"".join(line(x,y,round(x+21*math.cos(k*math.pi/4)),round(y+21*math.sin(k*math.pi/4)),d,7) for k in range(8))+circle(x,y,6,col)
    if kind=="cal": o+=rrect(x-18,y-15,36,34,6,d)+rrect(x-12,y-4,24,17,2,col)+line(x-9,y-20,x-9,y-13,d,5)+line(x+9,y-20,x+9,y-13,d,5)
    return o

# ---------- weather ----------
def wicon(day,x,y):
    c=f"[WEATHER.DAYS.{day}.CONDITION_DAY]"
    def any_(v): return " || ".join(f"{c} == {i}" for i in v)
    cloud=lambda col:circle(x-11,y+5,11,col)+circle(x+3,y-3,15,col)+circle(x+16,y+6,10,col)+rrect(x-12,y+3,30,13,5,col)
    sun=circle(x,y,11,AM)+"".join(line(round(x+16*math.cos(k*math.pi/4)),round(y+16*math.sin(k*math.pi/4)),round(x+21*math.cos(k*math.pi/4)),round(y+21*math.sin(k*math.pi/4)),AM,4) for k in range(8))
    rain=cloud("#FF94A3B8")+"".join(line(x+dx,y+22,x+dx-4,y+31,"#FF38BDF8",4) for dx in (-8,4,16))
    snow=cloud("#FFCBD5E1")+"".join(circle(x+dx,y+27,4,WH) for dx in (-9,3,15))
    partly=circle(x+9,y-9,13,AM)+cloud("#FFCBD5E1")
    return cond([("s",any_([1,8])),("p",any_([14])),("r",any_([4,6,9,10,12])),("w",any_([5,7,11]))],
                [("s",sun),("p",partly),("r",rain),("w",snow)],cloud("#FFCBD5E1"))
DOW=["SUN","MON","TUE","WED","THU","FRI","SAT"]
def weather():
    out=""
    for day,(cx,y) in enumerate([(318,104),(500,70),(682,104)]):
        if day==0: label=text(cx,y,150,"TODAY",26,MAIN,"inter_bold")
        else:
            label=cond([(f"d{i}",f"(([DAY_OF_WEEK] - 1 + {day}) % 7) == {i}") for i in range(7)],
                       [(f"d{i}",text(cx,y,150,DOW[i],26,MAIN,"inter_bold")) for i in range(7)])
        body=wicon(day,cx-56,y+42)+text(cx-26,y+44,110,"%s°",38,WH,"inter_bold","START",[f"[WEATHER.DAYS.{day}.TEMPERATURE_HIGH]"])
        body+=text(cx,y+88,200,"low %s°",23,MU,params=[f"[WEATHER.DAYS.{day}.TEMPERATURE_LOW]"])
        out+=label+cond([("a",f"[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.{day}.IS_AVAILABLE]")],[("a",body)],text(cx,y+40,120,"--",38,MU))
    return out

# ---------- configurable preset buttons ----------
PRESETS={"map":("Maps","com.google.android.apps.maps","#FF38BDF8"),"home":("Home","com.google.android.apps.chromecast.app",None),
 "phone":("Phone","PHONE",GR),"chat":("Messages","MESSAGE",VI),"alarm":("Alarm","ALARM",PK),"gear":("Settings","SETTINGS",MU),
 "batt":("Battery","BATTERY_STATUS",None),"cal":("Calendar","CALENDAR",MAIN)}
def preset(cfg,order,x,y,ly,lx):
    opts=""
    for k in order:
        label,target,col=PRESETS[k]; col=col or ACC
        if k=="batt":
            cap=text(lx,ly,160,"%d%%",23,MU,"inter_bold",params=["[BATTERY_PERCENT]"])
        else: cap=text(lx,ly,160,label.upper(),21,MU,"inter_bold")
        opts+=f'<ListOption id="{k}">'+group(icon(k,x,y,col)+lab(cap)+tap(x-55,y-48,110,110,target))+'</ListOption>'
    return f'<ListConfiguration id="{cfg}">{opts}</ListConfiguration>'

# ---------- clock ----------
def clock():
    fonts=[("bold","inter_bold",150),("thin","inter_light",150),("serif","serif",128),("mono","mono",122)]
    colors={"white":WH,"main":MAIN,"accent":ACC}
    def dc(x,y,w,h,fmt,font,size,col,align,variant):
        return f'<DigitalClock x="{x}" y="{y}" width="{w}" height="{h}">{variant}<TimeText format="{fmt}" hourFormat="SYNC_TO_DEVICE" align="{align}" x="0" y="0" width="{w}" height="{h}"><Font family="{font}" size="{size}" color="{col}">{""}</Font></TimeText></DigitalClock>'
    fopts=""
    for fid,fam,size in fonts:
        copts=""
        for cid,col in colors.items():
            on=group(dc(150,278,556,180,"hh:mm",fam,size,col,"END",AMB)+dc(716,344,80,80,"ss",fam,46,ACC,"START",AMB))
            off=group(dc(200,278,600,180,"hh:mm",fam,size,col,"CENTER",AMB))
            copts+=f'<ListOption id="{cid}">'+group(f'<BooleanConfiguration id="seconds"><BooleanOption id="TRUE">{on}</BooleanOption><BooleanOption id="FALSE">{off}</BooleanOption></BooleanConfiguration>')+'</ListOption>'
        fopts+=f'<ListOption id="{fid}">'+group(f'<ListConfiguration id="clockColor">{copts}</ListConfiguration>')+'</ListOption>'
    return f'<ListConfiguration id="font">{fopts}</ListConfiguration>'
def bigtime(y,h,size):
    return f'<DigitalClock x="50" y="{y}" width="900" height="{h}"><TimeText format="hh:mm" hourFormat="SYNC_TO_DEVICE" align="CENTER" x="0" y="0" width="900" height="{h}"><Font family="inter_light" size="{size}" color="#FFF1F5F9"></Font></TimeText></DigitalClock>'
def ambient_layer():
    def a(style,inner): return group(inner,attrs=' alpha="0"',extra=dimvar(f"[CONFIGURATION.dimStyle] == {style}"))
    def when(key,inner): return group(inner,extra=f'<Transform target="alpha" value="[CONFIGURATION.{key}] == 1 ? 255 : 0"/>')
    date=text(500,172,500,"%s %d %s",34,"#FFCBD5E1",params=["[DAY_OF_WEEK_S]","[DAY]","[MONTH_S]"])
    wx=wicon(0,372,285)+text(412,286,160,"%s°",44,WH,"inter_bold","START",["[WEATHER.TEMPERATURE]"])+text(500,358,500,"high %s°  ·  low %s°",25,MU,params=["[WEATHER.DAYS.0.TEMPERATURE_HIGH]","[WEATHER.DAYS.0.TEMPERATURE_LOW]"])
    wx=cond([("a","[WEATHER.IS_AVAILABLE] && [WEATHER.DAYS.0.IS_AVAILABLE]")],[("a",wx)],text(500,300,300,"no weather",25,MU))
    act=text(500,715,700,"%d steps  ·  %d%%",36,"#FF34D399","inter_bold",params=["[STEP_COUNT]","[STEP_PERCENT]"])
    hb=cond([("h","round([HEART_RATE]) > 0")],[("h",text(500,802,600,"%d bpm  ·  %d%% batt",28,MU,params=["[HEART_RATE]","[BATTERY_PERCENT]"]))],
            text(500,802,600,"%d%% batt",28,MU,params=["[BATTERY_PERCENT]"]))
    big=when("dimDate",date)+when("dimWeather",wx)+bigtime(390,260,250)+when("dimActivity",act)+when("dimHeart",hb)
    return a(0,big)+a(1,bigtime(278,180,150))

# ---------- side gauges ----------
def seg(angle0,angle1,col): return arc(500,500,466,angle0,angle1,col,20)
def lit(expr,inner,off_alpha=0):
    return group(inner,extra=f'<Transform target="alpha" value="{escape(expr, {chr(34): "&quot;"})}"/>')
def arctext(a0,a1,s,color,params):
    body=escape(s); body="<Template>"+body+"".join(f'<Parameter expression="{escape(p)}"/>' for p in params)+"</Template>" if params else body
    return f'<PartText x="0" y="0" width="1000" height="1000"><TextCircular centerX="500" centerY="500" width="866" height="866" startAngle="{a0}" endAngle="{a1}" direction="COUNTER_CLOCKWISE" align="CENTER" ellipsis="TRUE"><Font family="inter_bold" size="31" color="{color}">{body}</Font></TextCircular></PartText>'
def battery_track(): return "".join(left_seg(i,TRACK) for i in range(8))
def battery():
    out=""
    for i in range(8):
        col=RD if i<2 else (ACC if i<3 else GR)
        out+=lit(f"[BATTERY_PERCENT] > {i*12.5:.2f} ? 255 : 0",left_seg(i,col))
    return out+arctext(262,224,"BATTERY %d%%",GR,["[BATTERY_PERCENT]"])+tap(20,640,190,190,"BATTERY_STATUS")
def stress_seg(i,col): return seg(134-i*4.4-1.4,134-i*4.4,col)
def stress_track(): return "".join(stress_seg(i,TRACK) for i in range(8))
def frac(kind):
    if kind=="RANGED_VALUE": return "(([COMPLICATION.RANGED_VALUE_VALUE] - [COMPLICATION.RANGED_VALUE_MIN]) / ([COMPLICATION.RANGED_VALUE_MAX] - [COMPLICATION.RANGED_VALUE_MIN]))"
    return "([COMPLICATION.GOAL_PROGRESS_VALUE] / [COMPLICATION.GOAL_PROGRESS_TARGET_VALUE])"
def left_seg(i,col): return seg(226+i*4.4,226+i*4.4+1.4,col)
def bars(v,segf,col): return "".join(lit(f"{v} > {i/8:.3f} ? 255 : 0",segf(i,col)) for i in range(8))
def ringpic(a0,color,res):  # image-only data has no name, so show its picture
    cx,cy=(879,693) if a0<180 else (121,693)
    return cimg(cx-24,cy-24,48,res,tint=color if "MONOCHROMATIC" in res else None)
def ringlabel(a0,a1,color,number=None):
    title="[COMPLICATION.TITLE]"; body="[COMPLICATION.TEXT]"
    icon_=ringpic(a0,color,"[COMPLICATION.MONOCHROMATIC_IMAGE]")
    other=arctext(a0,a1,"%d",color,[number]) if number else icon_
    return cond([("both",f"textLength({title}) > 0 && textLength({body}) > 0"),("t",f"textLength({title}) > 0"),("b",f"textLength({body}) > 0")],
        [("both",arctext(a0,a1,"%s %s",color,[title,body])),("t",arctext(a0,a1,"%s",color,[title])),("b",arctext(a0,a1,"%s",color,[body]))],other)
def ring_slot(sid,name,x,segf,a0,a1,barfn,color,empty):
    y,w,h=564,225,290
    comps=[]
    for kind in ("RANGED_VALUE","GOAL_PROGRESS"):
        v=frac(kind); label=ringlabel(a0,a1,color,f"round([COMPLICATION.{kind}_VALUE])")
        if a0<180 and kind=="RANGED_VALUE": label=stress_label(v,label)  # stress levels: right ring, ranged data only
        comps.append((kind,local(x,y,barfn(v,kind)+label)))
    comps.append(("SHORT_TEXT",local(x,y,ringlabel(a0,a1,color))))
    for kind in ("MONOCHROMATIC_IMAGE","SMALL_IMAGE"):
        comps.append((kind,local(x,y,ringpic(a0,color,f"[COMPLICATION.{kind}]"))))
    comps.append(("EMPTY",local(x,y,empty)))
    return slot(sid,name,x,y,w,h," ".join(k for k,_ in comps),comps)
STRESS_LEVELS=[("RELAXED",GR),("NORMAL",AM),("MEDIUM",OR),("HIGH",RD)]
def quarters(v,make):
    return cond([("q1",f"{v} <= 0.25"),("q2",f"{v} <= 0.5"),("q3",f"{v} <= 0.75")],
                [(f"q{i+1}",make(*STRESS_LEVELS[i])) for i in range(3)],make(*STRESS_LEVELS[3]))
def stress_label(v,plain):
    def word(name,col):
        return cond([("t","textLength([COMPLICATION.TITLE]) > 0")],[("t",arctext(136,98,"%s · "+name,col,["[COMPLICATION.TITLE]"]))],arctext(136,98,name,col,[]))
    return f'<ListConfiguration id="stressWords"><ListOption id="0">{group(plain)}</ListOption><ListOption id="1">{group(quarters(v,word))}</ListOption></ListConfiguration>'
def by_level(v,kind):  # right ring bar: stress colours (ranged data only) or one theme colour
    one=bars(v,stress_seg,ACC)
    if kind!="RANGED_VALUE": return one
    lv=quarters(v,lambda name,col: bars(v,stress_seg,col))
    return f'<ListConfiguration id="stressWords"><ListOption id="0">{group(one)}</ListOption><ListOption id="1">{group(lv)}</ListOption></ListConfiguration>'

# ---------- complication slots ----------
SLOTKEY={1:"dimActivity",7:"dimDate",3:"dimButtons",4:"dimButtons",5:"dimButtons",6:"dimDate",9:"dimExtras",10:"dimHeart"}
def slot(sid,name,x,y,w,h,types,comps,default="EMPTY",dtype="EMPTY",shape="box"):
    if shape=="arc": b='<BoundingArc centerX="500" centerY="500" width="932" height="932" thickness="44" startAngle="54" endAngle="126"/>'
    else: b=f'<BoundingOval x="0" y="0" width="{w}" height="{h}"/>' if shape=="oval" else f'<BoundingBox x="0" y="0" width="{w}" height="{h}"/>'
    body="".join(f'<Complication type="{t}">{c}</Complication>' for t,c in comps)
    return f'<ComplicationSlot slotId="{sid}" name="{name}" displayName="{name}" supportedTypes="{types}" x="{x}" y="{y}" width="{w}" height="{h}">{full(SLOTKEY[sid])}<DefaultProviderPolicy defaultSystemProvider="{default}" defaultSystemProviderType="{dtype}"/>{b}{body}</ComplicationSlot>'
def local(x,y,inner):  # draw with screen coordinates inside a slot
    return group(inner,x=-x,y=-y)
def ct(cx,y,w,expr,size,color,font="inter_bold",align="CENTER"):
    return text(cx,y,w,"%s",size,color,font,align,[expr])
def cimg(x,y,s,res="[COMPLICATION.MONOCHROMATIC_IMAGE]",tint=None):
    t=f' tintColor="{tint}"' if tint else ""
    return f'<PartImage x="{x}" y="{y}" width="{s}" height="{s}"{t}><Image resource="{res}"/></PartImage>'
def circ_slot(sid,name,x,y,w,h,cx,cy,ly,col,fallback,default="EMPTY",dtype="EMPTY"):
    empty=local(x,y,fallback)
    mono=local(x,y,circle(cx,cy,36,col)+cimg(cx-22,cy-22,44,tint=DARK))
    small=local(x,y,cimg(cx-36,cy-36,72,"[COMPLICATION.SMALL_IMAGE]"))
    st=local(x,y,circle(cx,cy,36,col)+cimg(cx-22,cy-22,44,tint=DARK)+lab(ct(cx,ly,150,"[COMPLICATION.TEXT]",21,MU)))
    return slot(sid,name,x,y,w,h,"SHORT_TEXT MONOCHROMATIC_IMAGE SMALL_IMAGE EMPTY",
      [("SHORT_TEXT",st),("MONOCHROMATIC_IMAGE",mono),("SMALL_IMAGE",small),("EMPTY",empty)],default,dtype)
def calorie_slot(fallback):
    x,y,w,h,cx=228,440,170,95,313
    v=local(x,y,ct(cx,480,170,"[COMPLICATION.TEXT]",38,WH)+text(cx,524,180,"CALORIES",21,PK,"inter_bold"))
    return slot(1,"Calories",x,y,w,h,"SHORT_TEXT RANGED_VALUE EMPTY",[("SHORT_TEXT",v),("RANGED_VALUE",v),("EMPTY",local(x,y,fallback))])
def metric_slot(sid,name,x,cx,col,fallback):
    y,w,h=440,170,95
    base=lambda title: text(cx,524,180,title,21,col,"inter_bold")
    st=local(x,y,ct(cx,480,170,"[COMPLICATION.TEXT]",38,WH)+base(name.upper()))
    rv=local(x,y,ct(cx,480,170,"[COMPLICATION.TEXT]",38,WH)+base(name.upper())+line(cx-55,546,cx+55,546,TRACK,8)
        +'<PartDraw x="{0}" y="542" width="110" height="8"><Rectangle x="0" y="0" width="110" height="8"><Transform target="width" value="clamp(([COMPLICATION.RANGED_VALUE_VALUE] - [COMPLICATION.RANGED_VALUE_MIN]) / ([COMPLICATION.RANGED_VALUE_MAX] - [COMPLICATION.RANGED_VALUE_MIN]), 0, 1) * 110"/><Fill color="{1}"/></Rectangle></PartDraw>'.format(cx-55,col))
    return slot(sid,name,x,y,w,h,"SHORT_TEXT RANGED_VALUE EMPTY",[("SHORT_TEXT",st),("RANGED_VALUE",rv),("EMPTY",local(x,y,fallback))])

CITIES=[("chennai","Chennai",330),("dubai","Dubai",240),("singapore","Singapore",480),("tokyo","Tokyo",540),("utc","UTC",0)]
BTN=[("mic","RECORD","com.sec.android.app.voicenote",PK,"mic"),("music","SPOTIFY","com.spotify.music",GR,"music"),("batt","","BATTERY_STATUS",ACC,"batt"),
     ("wa","WHATSAPP","com.whatsapp","#FF22C55E","chat"),("msg","MESSAGES","MESSAGE",VI,"chat"),("phone","PHONE","PHONE",GR,"phone"),("alarm","ALARM","ALARM",PK,"alarm"),
     ("cal","CALENDAR","CALENDAR",MAIN,"cal"),("maps","MAPS","com.google.android.apps.maps","#FF38BDF8","map"),("home","HOME","com.google.android.apps.chromecast.app",AM,"home"),("gear","SETTINGS","SETTINGS",MU,"gear")]
def button(cfg,cx,cy,ly):
    opts=""
    for k,label,target,col,ic in BTN:
        cap=text(cx,ly,150,"%d%%",21,MU,"inter_bold",params=["[BATTERY_PERCENT]"]) if k=="batt" else text(cx,ly,150,label,21,MU,"inter_bold")
        opts+=f'<ListOption id="{k}">'+group(icon(ic,cx,cy,col)+lab(cap)+tap(cx-50,cy-40,100,115,target))+'</ListOption>'
    return f'<ListConfiguration id="{cfg}">{opts}</ListConfiguration>'
# sunrise / sunset worked out on the watch (NOAA approximation) for the chosen city
PLACES=[("chicago","Chicago",41.88,-87.63),("dallas","Dallas",32.78,-96.80),("houston","Houston",29.76,-95.37),("austin","Austin",30.27,-97.74),
        ("atlanta","Atlanta",33.75,-84.39),("newyork","New York",40.71,-74.01),("denver","Denver",39.74,-104.99),("phoenix","Phoenix",33.45,-112.07),
        ("losangeles","Los Angeles",34.05,-118.24),("seattle","Seattle",47.61,-122.33),("chennai","Chennai",13.08,80.27),("london","London",51.51,-0.13)]
def suntime(lat,lon,rise):
    g="(0.0172142 * ([DAY_OF_YEAR] - 1))"
    eq=f"(229.18 * (0.000075 + 0.001868 * cos({g}) - 0.032077 * sin({g}) - 0.014615 * cos(2 * {g}) - 0.040849 * sin(2 * {g})))"
    dec=f"(0.006918 - 0.399912 * cos({g}) + 0.070257 * sin({g}) - 0.006758 * cos(2 * {g}) + 0.000907 * sin(2 * {g}))"
    ha=f"deg(acos(-0.014544 / (cos(rad({lat})) * cos({dec})) - tan(rad({lat})) * tan({dec})))"
    sign="+" if rise else "-"
    return f"((720 - 4 * ({lon} {sign} {ha}) - {eq} + [TIMEZONE_OFFSET_DST] * 60 + 2880) % 1440)"

MORE="""plano,Plano,33.02,-96.70,PLA;frisco,Frisco,33.15,-96.82,FRI;mckinney,McKinney,33.20,-96.62,MCK;fortworth,Fort Worth,32.76,-97.33,FTW;sanantonio,San Antonio,29.42,-98.49,SAT;
naperville,Naperville,41.75,-88.15,NPV;schaumburg,Schaumburg,42.03,-88.08,SCH;boston,Boston,42.36,-71.06,BOS;philadelphia,Philadelphia,39.95,-75.17,PHL;washington,Washington DC,38.91,-77.04,DC;
richmond,Richmond,37.54,-77.44,RIC;charlotte,Charlotte,35.23,-80.84,CLT;raleigh,Raleigh,35.78,-78.64,RAL;nashville,Nashville,36.16,-86.78,BNA;miami,Miami,25.76,-80.19,MIA;
orlando,Orlando,28.54,-81.38,ORL;tampa,Tampa,27.95,-82.46,TPA;detroit,Detroit,42.33,-83.05,DET;columbus,Columbus,39.96,-83.00,CMH;indianapolis,Indianapolis,39.77,-86.16,IND;
milwaukee,Milwaukee,43.04,-87.91,MKE;minneapolis,Minneapolis,44.98,-93.27,MSP;stlouis,St Louis,38.63,-90.20,STL;kansascity,Kansas City,39.10,-94.58,KC;oklahomacity,Oklahoma City,35.47,-97.52,OKC;
neworleans,New Orleans,29.95,-90.07,NOLA;saltlake,Salt Lake City,40.76,-111.89,SLC;lasvegas,Las Vegas,36.17,-115.14,LAS;sandiego,San Diego,32.72,-117.16,SD;sanfrancisco,San Francisco,37.77,-122.42,SF;
sanjose,San Jose,37.34,-121.89,SJC;portland,Portland,45.52,-122.68,PDX;toronto,Toronto,43.65,-79.38,TOR;bengaluru,Bengaluru,12.97,77.59,BLR;hyderabad,Hyderabad,17.39,78.49,HYD;mumbai,Mumbai,19.08,72.88,BOM;delhi,Delhi,28.61,77.21,DEL;singapore,Singapore,1.35,103.82,SIN"""
CODES=dict(zip([p[0] for p in PLACES],["CHI","DAL","HOU","AUS","ATL","NYC","DEN","PHX","LA","SEA","CHE","LON"]))
for _c in MORE.replace("\n","").split(";"):
    _i,_nm,_la,_lo,_cd=_c.split(","); PLACES.append((_i,_nm,float(_la),float(_lo))); CODES[_i]=_cd
PLACES.sort(key=lambda p:p[1])
def sunside(rise,cid,lat,lon):
    tx=168; y=338 if rise else 402
    t=f"round({suntime(lat,lon,rise)})"
    h=f"round((floor({t} / 60) + 11) % 12 + 1)"
    return text(tx,y,120,"%d:%d%d",30,ACC,"inter_bold",params=[h,f"floor(({t} % 60) / 10)",f"{t} % 10"])
def sunmark(rise):
    ix=92; y=338 if rise else 402
    arrow=line(ix,y-10,ix,y-26,WH,4)+(line(ix-6,y-20,ix,y-27,WH,4)+line(ix+6,y-20,ix,y-27,WH,4) if rise else line(ix-6,y-16,ix,y-9,WH,4)+line(ix+6,y-16,ix,y-9,WH,4))
    return arrow+arc(ix,y+12,13,270,90,AM if rise else OR,6)+line(ix-22,y+13,ix+22,y+13,AM if rise else OR,4)
def sunrows():  # times calculated for a chosen city (drawn once); nothing for "auto"
    marks=sunmark(True)+sunmark(False)+tap(60,306,170,128,"com.samsung.android.watch.weather")
    opts='<ListOption id="auto">'+group("")+'</ListOption>'
    for cid,label,lat,lon in PLACES:
        opts+=f'<ListOption id="{cid}">'+group(marks+sunside(True,cid,lat,lon)+sunside(False,cid,lat,lon))+'</ListOption>'
    return f'<ListConfiguration id="place">{opts}</ListConfiguration>'
def when_auto(inner):  # show a slot's content only when the location setting is "auto"
    return '<ListConfiguration id="place"><ListOption id="auto">'+group(inner)+'</ListOption>'+"".join(f'<ListOption id="{p[0]}">'+group("")+'</ListOption>' for p in PLACES)+'</ListConfiguration>'
def placecol():  # fallback name: the chosen city
    opts='<ListOption id="auto">'+group(text(862,338,220,"SET CITY",23,MU,"inter_bold"))+'</ListOption>'
    for cid,label,_,_ in PLACES:
        name=CODES[cid] if len(label)>10 else label.upper()
        opts+=f'<ListOption id="{cid}">'+group(text(862,338,220,name,23,WH,"inter_bold"))+'</ListOption>'
    return f'<ListConfiguration id="place">{opts}</ListConfiguration>'
def city_slot():  # actual location name, from a data source such as the weather app
    x,y,w,h=762,312,200,52
    here=local(x,y,ct(862,338,200,"[COMPLICATION.TEXT]",23,WH))
    return slot(6,"Location name",x,y,w,h,"LONG_TEXT SHORT_TEXT EMPTY",[("LONG_TEXT",here),("SHORT_TEXT",here),("EMPTY",local(x,y,placecol()))])
def sun_slot():  # next sunrise or sunset for the current location; chosen city until a source exists
    x,y,w,h=58,306,184,132
    st=local(x,y,when_auto(cimg(114,314,48,tint=AM)+ct(140,388,180,"[COMPLICATION.TEXT]",32,ACC)))
    return slot(7,"Sunrise and sunset",x,y,w,h,"SHORT_TEXT EMPTY",
      [("SHORT_TEXT",st),("EMPTY",local(x,y,when_auto(text(140,370,180,"SET CITY",26,MU,"inter_bold"))))],"SUNRISE_SUNSET","SHORT_TEXT")
def scene():
    s=""
    # decorative arcs
    s+=hide(arc(500,830,720,-15,15,MAIN,4,ry=610)+arc(500,231,720,204,156,MAIN,4,ry=610,direction="COUNTER_CLOCKWISE") )
    s+=hide(weather()+tap(230,55,540,160,"com.samsung.android.watch.weather"),"dimWeather")
    # date (tap: calendar)
    s+=hide(text(373,268,130,"%s",32,WH,"inter_bold",params=["[DAY_OF_WEEK_S]"])+text(505,268,200,"%d %s",32,ACC,"inter_bold",params=["[DAY]","[MONTH_S]"])+text(646,268,130,"%d",32,WH,"inter_bold",params=["[YEAR]"])+tap(330,242,340,52,"CALENDAR"),"dimDate")
    s+=hide(text(862,402,170,"%s",30,ACC,"inter_bold",params=["[TIMEZONE_ABB]"]),"dimDate")
    s+=hide(clock())
    # steps (centre column) and dividers
    s+=hide(text(500,482,190,"%d",54,WH,"inter_bold",params=["[STEP_COUNT]"])+text(500,524,180,"STEPS",21,GR,"inter_bold")
        +line(403,462,403,532,"#FF334155",3)+line(597,462,597,532,"#FF334155",3)+tap(408,440,184,105,"com.samsung.android.wear.shealth"),"dimActivity")
    # heart rate zone bar
    heart=circle(260,580,13,RD)+circle(280,580,13,RD)+line(251,586,270,605,RD,10)+line(289,586,270,605,RD,10)+circle(270,589,10,RD)
    pts=[(310,598)]
    for k in range(4):
        x=310+k*92
        pts+=[(x+18,598),(x+27,588),(x+36,598),(x+44,607),(x+52,562),(x+61,622),(x+69,598),(x+80,586),(x+92,598)]
    def hr(live,hc):
        col=MU  # graph and BPM label stay neutral; heart and live dot carry the colour
        ys=[22,18,20,6,14,-4,2,-22,-8,-30,-12,-16,4,-6,-26,-18,-34,-10,-2,-14,8]
        p=[(310+round(i*17.6),598+y) for i,y in enumerate(ys)]
        fill="".join(line(x,y+8,x,628,"#40"+col[3:],8) for x,y in p if y+8<628)
        pulse=fill+"".join(line(a,b,c,d,col,6) for (a,b),(c,d) in zip(p,p[1:]))+circle(p[-1][0],p[-1][1],13,hc)
        h=circle(260,580,13,hc)+circle(280,580,13,hc)+line(251,586,270,605,hc,10)+line(289,586,270,605,hc,10)+circle(270,589,10,hc)
        num=text(728,588,110,"%d",44,WH,"inter_bold",params=["[HEART_RATE]"]) if live else text(728,588,110,"--",44,MU)
        return h+pulse+num+text(728,628,100,"BPM",18,col,"inter_bold")
    # heart icon and live dot follow the current reading
    V="round([HEART_RATE])"  # some watches supply HEART_RATE as text
    s+=hide(local(0,-12,cond([("none",V+" <= 0"),("low",V+" < 60"),("ok",V+" < 100"),("up",V+" < 140"),("high",V+" >= 140")],
                 [("none",hr(False,MU)),("low",hr(True,"#FF38BDF8")),("ok",hr(True,GR)),("up",hr(True,AM)),("high",hr(True,RD))],hr(True,MU))
        +tap(230,552,540,90,"HEALTH_HEART_RATE")),"dimHeart")
    # side gauges
    s+=hide(battery_track(),"dimHeart")
    s+=hide(stress_track(),"dimExtras")
    # preset shortcuts
    s+=hide(preset("leftApp",["map","phone","chat","alarm","gear"],112,500,562,135),"dimButtons")
    s+=hide(preset("rightApp",["home","phone","chat","alarm","gear"],888,500,562,865),"dimButtons")
    # bottom divider
    s+=hide(line(500,852,500,975,"#FF334155",3),"dimExtras")
    s+=ambient_layer()
    # ---- slots (8) ----
    SH="com.samsung.android.wear.shealth"
    s+=calorie_slot(text(313,480,170,"--",38,WH,"inter_bold")+text(313,524,180,"CALORIES",21,PK,"inter_bold")+tap(228,440,170,95,SH))
    s+=hide(text(687,480,170,"%d%%",38,WH,"inter_bold",params=["[STEP_PERCENT]"])+text(687,524,180,"STEP GOAL",21,VI,"inter_bold")+tap(602,440,170,95,SH),"dimActivity")
    s+=hide(sunrows(),"dimDate")
    s+=sun_slot()
    mic=button("btn1",364,736,792)
    s+=circ_slot(3,"Bottom left button",314,696,100,115,364,736,792,PK,mic)
    mus=button("btn2",500,744,800)
    s+=circ_slot(4,"Bottom middle button",450,704,100,115,500,744,800,GR,mus)
    # third button: customizable complication, battery by default
    bat=button("btn3",636,736,792)
    s+=circ_slot(5,"Bottom right button",586,696,100,115,636,736,792,ACC,bat)
    # second time zone: cities without daylight saving, chosen under Customize
    opts=""
    for cid,label,off in CITIES:
        ist=f"(([HOUR_0_23] * 60 + [MINUTE] - [TIMEZONE_OFFSET_DST] * 60 + {off} + 2880) % 1440)"
        h12=f"round((floor({ist} / 60) + 11) % 12 + 1)"; mm=f"round({ist} % 60)"
        cases=[]
        for key,expr,sfx,pad in [("p0",f"{ist} >= 720 && {ist} % 60 < 10","PM","0"),("p",f"{ist} >= 720","PM",""),("a0",f"{ist} % 60 < 10","AM","0"),("a",f"{ist} < 720","AM","")]:
            cases.append((key,expr,text(398,905,190,f"%d:{pad}%d {sfx}",30,WH,"inter_bold",params=[h12,mm])))
        body=text(398,866,185,label.upper(),21,MU,"inter_bold")+cond([(k,e) for k,e,_ in cases],[(k,v) for k,_,v in cases])
        opts+=f'<ListOption id="{cid}">'+group(body)+'</ListOption>'
    chn=icon("globe",398,953,"#FF60A5FA",24)+f'<ListConfiguration id="city">{opts}</ListConfiguration>'+tap(285,839,215,150,"com.samsung.android.watch.worldclock")
    s+=hide(chn,"dimExtras")
    s+=ring_slot(10,"Left ring",10,left_seg,262,224,lambda v,kind: bars(v,left_seg,GR),GR,battery())
    wa=icon("chat",602,953,"#FF22C55E",24)+lab(text(602,866,185,"WHATSAPP",21,MU,"inter_bold"))+text(602,905,190,"%d unread",28,WH,"inter_bold",params=["[UNREAD_NOTIFICATION_COUNT]"])+tap(505,839,210,150,"com.whatsapp")
    s+=hide(wa,"dimExtras")
    s+=city_slot()
    # right ring: whatever is selected; stress is only the suggestion
    s+=ring_slot(9,"Right ring",765,stress_seg,136,98,by_level,AM,arctext(136,98,"SELECT DATA",AM,[])+tap(775,640,200,170,"com.samsung.android.wear.shealth/com.samsung.android.wear.shealth.app.stress.StressActivity"))
    return s

def cfg():
    def lc(i,d,label,opts): return f'<ListConfiguration id="{i}" displayName="{label}" defaultValue="{d}">'+"".join(f'<ListOption id="{a}" displayName="opt_{a}" icon="ic_{a}"/>' for a in opts)+'</ListConfiguration>'
    themes=[("ocean","#FF22D3EE #FFFBBF24"),("aurora","#FF34D399 #FFA78BFA"),("sunset","#FFFB923C #FFFB7185"),("ice","#FFE2E8F0 #FF60A5FA"),("ruby","#FFEF4444 #FFFBBF24"),("lime","#FFA3E635 #FF22D3EE")]
    o='<UserConfigurations><ColorConfiguration id="theme" displayName="cfg_theme" defaultValue="ocean">'+"".join(f'<ColorOption id="{a}" displayName="opt_{a}" colors="{c}"/>' for a,c in themes)+'</ColorConfiguration>'
    o+=lc("font","bold","cfg_font",["bold","thin","serif","mono"])+lc("clockColor","white","cfg_clockColor",["white","main","accent"])
    o+='<BooleanConfiguration id="seconds" displayName="cfg_seconds" defaultValue="TRUE"/>'
    def sw(i,d,label,a,b,ia=None,ib=None): return f'<ListConfiguration id="{i}" displayName="{label}" defaultValue="{d}"><ListOption id="0" displayName="{a}" icon="ic_{ia or a[4:]}"/><ListOption id="1" displayName="{b}" icon="ic_{ib or b[4:]}"/></ListConfiguration>'
    o+=sw("stressWords","0","cfg_stressWords","opt_no","opt_yes","off","on")
    o+=sw("dimStyle","0","cfg_dimStyle","opt_bigclock","opt_alldata")
    for k in ["dimDate","dimWeather","dimActivity","dimHeart","dimButtons","dimExtras"]: o+=sw(k,"1","cfg_"+k,"opt_off","opt_on")
    o+=lc("leftApp","map","cfg_left",["map","phone","chat","alarm","gear"])+lc("rightApp","home","cfg_right",["home","phone","chat","alarm","gear"])+lc("city","chennai","cfg_city",[c[0] for c in CITIES])+lc("place","auto","cfg_place",["auto"]+[p[0] for p in PLACES])
    o+='<BooleanConfiguration id="labels" displayName="cfg_labels" defaultValue="TRUE"/>'
    o+=lc("btn1","mic","cfg_btn1",[b[0] for b in BTN])+lc("btn2","music","cfg_btn2",[b[0] for b in BTN])+lc("btn3","batt","cfg_btn3",[b[0] for b in BTN])
    return o+'</UserConfigurations>'

xml=('<?xml version="1.0" encoding="utf-8"?><WatchFace width="1000" height="1000" clipShape="CIRCLE"><Metadata key="CLOCK_TYPE" value="DIGITAL"/><Metadata key="PREVIEW_TIME" value="09:20:36"/>'
     +cfg()+'<Scene backgroundColor="#FF000000">'+scene()+'</Scene></WatchFace>').replace('<Fill color="#00000000"/>','<Fill color="#00000000"/>')
open("res/raw/watchface.xml","w").write(xml)
S={"app_name":"Orbit Dashboard","cfg_theme":"Color theme","cfg_font":"Clock font","cfg_clockColor":"Clock color","cfg_seconds":"Show seconds","cfg_stressWords":"Stress words and colors","cfg_left":"Left side button","cfg_right":"Right side button","cfg_city":"World clock city","cfg_place":"Sunrise/sunset location","opt_auto":"Auto (watch location)","cfg_labels":"Show labels","cfg_dimStyle":"Dim screen style","opt_bigclock":"Big clock","opt_alldata":"All data","opt_off":"Hide","opt_on":"Show","opt_no":"Off","opt_yes":"On",
 "cfg_dimDate":"Dim: date and sun times","cfg_dimWeather":"Dim: weather","cfg_dimActivity":"Dim: activity","cfg_dimHeart":"Dim: heart and battery","cfg_dimButtons":"Dim: buttons (All data)","cfg_dimExtras":"Dim: bottom and stress (All data)","cfg_btn1":"Bottom left app","cfg_btn2":"Bottom middle app","cfg_btn3":"Bottom right app",**{"opt_"+p[0]:p[1] for p in PLACES},"opt_mic":"Voice recorder","opt_music":"Spotify","opt_wa":"WhatsApp","opt_msg":"Messages","opt_maps":"Maps","opt_chennai":"Chennai","opt_dubai":"Dubai","opt_singapore":"Singapore","opt_tokyo":"Tokyo","opt_utc":"UTC",
 "opt_ocean":"Ocean","opt_aurora":"Aurora","opt_sunset":"Sunset","opt_ice":"Ice","opt_ruby":"Ruby","opt_lime":"Lime","opt_thin":"Light","opt_bold":"Bold","opt_serif":"Serif","opt_mono":"Mono","opt_white":"White","opt_main":"Theme main","opt_accent":"Theme accent",
 "opt_map":"Maps","opt_home":"Google Home","opt_phone":"Phone","opt_chat":"Messages","opt_alarm":"Alarm","opt_gear":"Settings","opt_batt":"Battery","opt_cal":"Calendar"}
open("res/values/strings.xml","w").write('<resources>'+"".join(f'<string name="{k}">{v}</string>' for k,v in S.items())+'</resources>')
