"""Upendra's profile, drawn as the full stack: scroll down from the desk to the ports."""
from lib import *
import re, sys
CREAM, LAMP, INK = "#fbe9cf", "#ffdc94", "#0a1024"
Y = [0, 820, 1470, 2050, 2600, 3080, 3680, 4240, 4880, 5440, 5810, 6320]          # where each floor starts
defs, css, layers = [], [], []
def L(k, s): layers.append((k, s))
def kf(name, frames, dur, ease="linear", extra=""): css.append(f"@keyframes {name}{{{frames}}}.{name}{{animation:{name} {dur}s {ease} infinite;{extra}}}")
FB = "transform-box:fill-box;transform-origin:center;"
defs.append('<pattern id="dots" width="40" height="40" patternUnits="userSpaceOnUse"><circle cx="20" cy="20" r="1.6" fill="#fff" fill-opacity=".09"/></pattern>')
ROOM = {1:("#0c1330","#1c2047"),2:("#3b2f60","#6a4a74"),3:("#164250","#0e2b38"),4:("#23507a","#173556"),5:("#1a5f69","#114652"),6:("#0f4159","#0a2b40"),7:("#07302b","#041a18"),8:("#4b2c40","#71433f"),9:("#1d2b55","#27406b"),10:("#22305a","#1b2547"),11:("#33224f","#553058")}
for k,(a,b) in ROOM.items():
    defs.append(grad(f"rm{k}", Y[k-1], Y[k], [(0,a),(1,b)]))
    L(k, f'<rect x="-1" y="{Y[k-1]-1}" width="1002" height="{Y[k]-Y[k-1]+2}" fill="url(#rm{k})"/>'+(f'<rect y="{Y[k-1]}" width="1000" height="{Y[k]-Y[k-1]}" fill="url(#dots)"/>' if k != 7 else ""))
def slab(k, tag):
    y = Y[k-1]; w = MONO.width(tag, 20)+34
    L(k, f'<rect x="-1" y="{y-1}" width="1002" height="19" fill="{INK}"/><path d="M0,{y+18}H1000" stroke="#fff" stroke-opacity=".16" stroke-width="2"/><path d="M64,{y+17}h{w:.0f}v24a8,8 0 0 1 -8,8h-{w-16:.0f}a8,8 0 0 1 -8,-8Z" fill="{INK}"/>'+mono(tag, 81, y+39, 20, "#b9c4e6"))
kf("flow", "to{stroke-dashoffset:-60}", 1.7)
def cable(k, d): L(k, f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{LAMP}" stroke-opacity=".26" stroke-width="5" stroke-linejoin="round"/><path class="flow" d="{d}" fill="none" stroke="{LAMP}" stroke-width="5" stroke-dasharray="13 47" stroke-linecap="round" stroke-linejoin="round"/>')

# ================================================================== 1 the desk
r = random.Random(2)
defs.append(rad("scr", 500, 330, 640, [(0,"#7f8fe0",.36),(.6,"#7f6fc0",.13),(1,"#7f6fc0",0)]))
defs.append(rad("lmp", 902, 610, 330, [(0,LAMP,.5),(.35,"#ffb877",.17),(1,"#ffb877",0)]))
cable(1, "M826,770V822")
s = '<circle cx="500" cy="330" r="640" fill="url(#scr)"/>'
s += f'<rect x="54" y="34" width="892" height="556" rx="24" fill="#070b1a"/><rect x="54" y="34" width="892" height="556" rx="24" fill="none" stroke="#8d9ae0" stroke-opacity=".35" stroke-width="2"/>'
defs.append(grad("sc", 48, 576, [(0,"#17214a"),(.55,"#242457"),(1,"#33285c")]))
s += '<rect x="68" y="48" width="864" height="528" rx="13" fill="url(#sc)"/>'
defs.append(grad("nm", 80, 350, [(0,"#fff6e4"),(1,"#ffd3a8")]))
s += title("Upendra", 100, 196, 168, "url(#nm)")+title("Dasanayaka", 100, 350, 168, "url(#nm)")
KEY, STR, PRO, CM, PL = "#e79ab0", "#9fdcb8", "#9fc3ff", "#8d95c4", "#dfe5fb"
code = [[("const ",KEY),("upendra",LAMP),(" = {",PL)],[("  job",PRO),(": ",PL),('"software engineer"',STR),(",",PL)],[("  from",PRO),(": ",PL),('"Sri Lanka"',STR),(",",PL)],
        [("  ships",PRO),(": [",PL),('"web"',STR),(", ",PL),('"desktop"',STR),(", ",PL),('"Android"',STR),("],",PL)],[("};",PL)],[("// scroll down the stack",CM)]]
cw = MONO.width("m", 19); TOT = 22; t = 1.2; cd = ""
for i, ln in enumerate(code):
    x, y = 102, 402+i*29; nch = sum(len(a) for a,_ in ln)
    for a, c in ln: cd += mono(a, x, y, 19, c); x += cw*len(a)
    d = nch*.062; p0, p1 = 100*t/TOT, 100*(t+d)/TOT; t += d+.35; wd = cw*nch+6
    defs.append("")
    css.append(f"@keyframes cv{i}{{0%,{p0:.2f}%{{transform:translateX(0);animation-timing-function:steps({nch})}}{p1:.2f}%,to{{transform:translateX({wd:.0f}px)}}}}.cv{i}{{animation:cv{i} {TOT}s linear infinite}}")
    css.append(f"@keyframes ck{i}{{0%,{max(p0-.01,0):.2f}%{{opacity:0}}{p0:.2f}%,{p1+1.2:.2f}%{{opacity:1}}{p1+1.21:.2f}%,to{{opacity:0}}}}.ck{i}{{animation:ck{i} {TOT}s linear infinite}}")
    cd += f'<clipPath id="cl{i}"><rect x="100" y="{y-19}" width="{wd+4:.0f}" height="27"/></clipPath><g clip-path="url(#cl{i})"><g class="cv{i}"><rect x="100" y="{y-20}" width="{wd+8:.0f}" height="29" fill="url(#sc)"/><rect class="ck{i}" x="101" y="{y-16}" width="10" height="21" fill="{LAMP}"/></g></g>'
kf("cdf", "0%,1%{opacity:0}4%,95%{opacity:1}99%,to{opacity:0}", TOT)
s += f'<g class="cdf">{cd}</g>'
# terminal, with the error that sets up the ghost two floors down
s += f'<rect x="628" y="396" width="276" height="152" rx="9" fill="#0a0f24" fill-opacity=".82"/><circle cx="646" cy="413" r="4.5" fill="#e58578"/><circle cx="661" cy="413" r="4.5" fill="#f0c274"/><circle cx="676" cy="413" r="4.5" fill="#8fd3a8"/>'
s += mono("$ npm run dev", 644, 450, 18, PL)+mono("Error: port 3000", 644, 480, 18, "#f2a08f")+mono("is already in use", 644, 506, 18, "#f2a08f")+mono("$", 644, 534, 18, PL)
kf("cu", "0%,49%{opacity:1}50%,to{opacity:0}", 1.2); s += f'<rect class="cu" x="664" y="519" width="10" height="19" fill="{LAMP}"/>'
s += '<path d="M440,590h120l14,62h-148Z" fill="#0d1328"/>'
# desk
s += '<circle cx="902" cy="610" r="330" fill="url(#lmp)"/><rect x="0" y="652" width="1000" height="20" fill="#7a4d4a"/><rect x="0" y="652" width="1000" height="4" fill="#c98468"/><rect x="0" y="672" width="1000" height="10" fill="#4b3040"/><path d="M70,682h26v138h-26ZM924,682h26v138h-26Z" fill="#3a2738"/>'
s += f'<path d="M902,652V566" stroke="#d9b48a" stroke-width="7"/><path d="M864,572L884,526H920L940,572Z" fill="{LAMP}"/><path d="M864,572L884,526H920L940,572Z" fill="#f2a26e" fill-opacity=".25"/><path d="M880,652h44" stroke="#d9b48a" stroke-width="9" stroke-linecap="round"/>'
s += '<path d="M150,612h48v40h-48Z" fill="#e0dcea"/><path d="M198,620h11a10,10 0 0 1 0,20h-11" fill="none" stroke="#e0dcea" stroke-width="6"/><path d="M160,624l7,7l-7,7M173,640h10" stroke="#5a5f92" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
kf("stm", "0%{transform:translateY(8px);opacity:0}35%{opacity:.5}to{transform:translateY(-20px);opacity:0}", 4.5)
s += "".join(f'<path class="stm" style="animation-delay:-{k*1.5}s" d="M{162+k*11},606q-6,-9 0,-17t0,-17" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>' for k in range(3))
s += '<path d="M74,652v-30h34v30Z" fill="#b8655c"/><path d="M91,624C72,604 66,584 72,566C88,578 94,600 91,624ZM91,624C92,598 100,578 118,570C118,592 108,612 91,624ZM91,624C78,618 62,614 50,618C60,630 78,632 91,624Z" fill="#5fa38c"/>'
# computer under the desk
s += '<rect x="782" y="694" width="88" height="124" rx="8" fill="#10162e"/><rect x="782" y="694" width="88" height="124" rx="8" fill="none" stroke="#7f8fe0" stroke-opacity=".5" stroke-width="2"/>'
kf("sp", "to{transform:rotate(360deg)}", 3, "linear", FB)
s += '<circle cx="826" cy="742" r="29" fill="#1d2550" stroke="#8fd3e0" stroke-width="4"/><g class="sp"><circle cx="826" cy="742" r="24" fill="none"/>'+"".join(f'<path transform="rotate({a} 826 742)" d="M826,742q16,-6 14,-21q-10,-3 -14,21Z" fill="#8fd3e0"/>' for a in range(0,360,60))+'</g>'
# the programmer, from behind
s += '<path d="M414,820V764q0,-34 34,-34h110q34,0 34,34v56Z" fill="#1a1636"/>'
s += '<path d="M366,820C366,716 398,676 456,660Q503,682 550,660C608,676 640,716 640,820Z" fill="#2b2560"/><path d="M366,820C366,716 398,676 456,660C430,690 412,740 410,820Z" fill="#3a3480"/><path d="M452,662Q503,712 554,662Q530,640 503,640T452,662Z" fill="#3f3888"/>'
s += '<path d="M476,664v-34h54v34q-27,16 -54,0Z" fill="#7b4f4c"/><path d="M448,580q0,-62 55,-62t55,62q0,34 -16,54q-14,16 -39,16t-39,-16q-16,-20 -16,-54Z" fill="#171226"/><path d="M448,580q0,-62 55,-62q20,0 34,9q-46,2 -60,40q-8,26 -4,66q-25,-14 -25,-53Z" fill="#2a2348"/>'
s += '<path d="M446,588a57,62 0 0 1 114,0" fill="none" stroke="#e9e3f5" stroke-width="9"/><rect x="434" y="572" width="21" height="48" rx="10" fill="#e07f6c"/><rect x="551" y="572" width="21" height="48" rx="10" fill="#b95c55"/>'
kf("hd", "0%,to{transform:translateY(0)}50%{transform:translateY(3px)}", 3.4, "ease-in-out")
L(1, s)

# ================================================================== 2 app: WakeMeUp, the train lives in the phone
slab(2, "app")
PX, PY, PW, PH = 606, 880, 300, 548
cable(2, f"M826,{Y[1]}V850Q826,864 812,864H770Q756,864 756,878V{Y[2]+2}")
R1 = ridge(3, 632, 20, 120, 5, .52, lambda x: 60*math.exp(-((x-900)/110)**2)+30*math.exp(-((x-500)/70)**2))
R2 = ridge(9, 716, 26, 150, 5, .5, lambda x: 50*math.exp(-((x-420)/110)**2)+50*math.exp(-((x-985)/110)**2))
R3 = ridge(21, 800, 24, 170, 5, .5, lambda x: 60*math.exp(-((x-1010)/150)**2)+40*math.exp(-((x-330)/130)**2))
R4 = ridge(33, 900, 22, 150, 5, .5, lambda x: 60*math.exp(-((x-1000)/130)**2))
defs.append(grad("psk", 440, 720, [(0,"#2b2f66"),(.4,"#8a628c"),(.75,"#e2a08b"),(1,"#f6cb9b")]))
sc = '<rect x="250" y="400" width="700" height="900" fill="url(#psk)"/><circle cx="640" cy="630" r="50" fill="#fff1cf"/>'
for i,(pts,a,b) in enumerate(((R1,"#c08590","#eab39b"),(R2,"#96688a","#c78f94"),(R3,"#67547f","#a07b93"),(R4,"#443f69","#80708f"))):
    defs.append(grad(f"pr{i}", 600+i*80, 900+i*110, [(0,a),(1,b)])); sc += f'<path d="{area([p for p in pts if 230<=p[0]<=970],1300)}" fill="url(#pr{i})"/>'
DK = 986; ARW, PIER, BX = 68, 26, 72; hol = inn = ""
for k in range(2,10):
    a = BX+PIER+k*(ARW+PIER); b = a+ARW; q = ARW/2; sp_ = DK+30+q
    hol += f"M{a},1262V{sp_}A{q},{q} 0 0 1 {b},{sp_}V1262Z"; inn += f"M{a},1262V{sp_}A{q},{q} 0 0 1 {b},{sp_}A{q},{q+3} 0 0 0 {a+11},{sp_+8}V1262Z"
defs.append(grad("st", DK-20, 1262, [(0,"#8a5a62"),(.25,"#5f4560"),(1,"#4d466b")]))
br = f"M230,{DK-14}H970V1262H230Z{hol}"
cars = ""; X = 0; r = random.Random(4); defs.append(grad("cb", -58, 0, [(0,"#2d5f80"),(1,"#1a3a57")]))
for k in range(5):
    cars += f'<path d="M{X},-6V-50Q{X},-58 {X+8},-58H{X+96}Q{X+104},-58 {X+104},-50V-6Z" fill="url(#cb)"/><path d="M{X},-20H{X+104}" stroke="#f0d6ac" stroke-width="3"/><path d="M{X+104},-16h7" stroke="#132338" stroke-width="5"/>'
    cars += "".join(f'<rect x="{X+9+j*15.4:.1f}" y="-46" width="10.5" height="18" rx="2" fill="{LAMP if r.random()>.12 else "#3d5b73"}"/>' for j in range(6)); X += 111
cars += f'<path d="M{X},-6V-52Q{X},-59 {X+8},-59H{X+104}Q{X+126},-57 {X+134},-28V-6Z" fill="#c4574a"/><path d="M{X},-22H{X+134}" stroke="#f0d6ac" stroke-width="4"/><path d="M{X+94},-52H{X+108}Q{X+119},-49 {X+124},-34H{X+94}Z" fill="{LAMP}"/>'
TL = X+134; T0, T1, PER = 60-TL, 1010, 24; PIN = 800
hit = lambda x: 100*(x-TL-T0)/(T1-T0)
kf("tr", f"from{{transform:translate({T0}px,{DK-10}px)}}to{{transform:translate({T1}px,{DK-10}px)}}", PER)
sc += f'<path d="{br}" fill="url(#st)" fill-rule="evenodd"/><path d="{inn}" fill="#2d2748"/><g class="tr">{cars}</g><path d="M230,{DK-14}H970V{DK}H230Z" fill="#a8736c"/><path d="M{PIN},{DK-14}V900" stroke="#2c2546" stroke-width="5"/><path d="M{PIN},912C{PIN-12},888 {PIN-32},880 {PIN-32},858A32,32 0 1 1 {PIN+32},858C{PIN+32},880 {PIN+12},888 {PIN},912Z" fill="{LAMP}"/><circle cx="{PIN}" cy="858" r="12" fill="#5d4a75"/>'
p = f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="44" fill="#090d1f"/><rect x="{PX+1.5}" y="{PY+1.5}" width="{PW-3}" height="{PH-3}" rx="43" fill="none" stroke="#c9b6e0" stroke-opacity=".6" stroke-width="3"/>'
p += f'<clipPath id="ph"><rect x="{PX+13}" y="{PY+13}" width="{PW-26}" height="{PH-26}" rx="32"/></clipPath><clipPath id="ps"><rect x="{PX+13}" y="{PY+13}" width="{PW-26}" height="297"/></clipPath><g clip-path="url(#ph)"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="#17152f"/><g clip-path="url(#ps)"><g transform="translate({PX+13-300*.46:.1f},{PY+13-470*.46:.1f}) scale(.46)">{sc}</g></g><rect x="{PX}" y="{PY+308}" width="{PW}" height="300" fill="#17152f"/></g>'
p += f'<rect x="{PX+110}" y="{PY+24}" width="80" height="20" rx="10" fill="#090d1f"/>'
steps = [(2,hit(420),"2.4 km"),(hit(420),hit(560),"1.6 km"),(hit(560),hit(680),"900 m"),(hit(680),hit(770),"500 m"),(hit(770),hit(1500),"Wake up"),(hit(1500),99,"Good trip")]
p += body(["To your stop"], PX+40, PY+350, 22, "#b7abd3")
for i,(a,b,tx) in enumerate(steps):
    a = max(a,0); css.append(f"@keyframes d{i}{{0%,{a:.2f}%{{opacity:0}}{a+.02:.2f}%,{b:.2f}%{{opacity:1}}{min(b+.02,100):.2f}%,to{{opacity:0}}}}.d{i}{{opacity:0;animation:d{i} {PER}s linear infinite}}")
    p += f'<g class="d{i}">{title(tx, PX+39, PY+412, 62, LAMP if i==4 else CREAM)}</g>'
c = hit(770)
p += f'<rect x="{PX+38}" y="{PY+438}" width="224" height="9" rx="4.5" fill="#372f5a"/><clipPath id="pb"><rect x="{PX+38}" y="{PY+438}" width="224" height="9" rx="4.5"/></clipPath><g clip-path="url(#pb)"><rect class="pbr" x="{PX+38}" y="{PY+438}" width="224" height="9" fill="{LAMP}"/></g>'
css.append(f"@keyframes pbr{{0%{{transform:scaleX(0);opacity:1}}{c:.1f}%,96%{{transform:scaleX(1);opacity:1}}99%{{transform:scaleX(1);opacity:0}}to{{transform:scaleX(0);opacity:0}}}}.pbr{{transform-box:fill-box;transform-origin:0 50%;animation:pbr {PER}s linear infinite}}")
p += f'<rect x="{PX+38}" y="{PY+466}" width="224" height="48" rx="24" fill="#c4574a"/>'+body(["Hold to stop"], PX+150, PY+498, 23, "#fff3e2", anchor="middle")
for i in range(6):
    p0 = c+i*3.4; css.append(f"@keyframes w{i}{{0%,{p0:.1f}%{{transform:scale(.8);opacity:0}}{p0+.6:.1f}%{{opacity:.95}}{p0+5.5:.1f}%,to{{transform:scale(1.16);opacity:0}}}}.w{i}{{{FB}animation:w{i} {PER}s linear infinite}}")
    p += f'<g class="w{i}"><rect x="{PX-26}" y="{PY-26}" width="{PW+52}" height="{PH+52}" fill="none"/><path d="M{PX-20},{PY+190}q-26,84 0,168M{PX+PW+20},{PY+190}q26,84 0,168" fill="none" stroke="{LAMP}" stroke-width="7" stroke-linecap="round"/></g>'
L(2, p+title("WakeMeUp", 64, 1072, 92)+body(["An Android alarm that goes", "by distance, not time. It", "wakes you before your bus", "or train stop."], 67, 1124, 31))

# ================================================================== 3 process: DevDeck
slab(3, "process")
cable(3, f"M756,{Y[2]}V1594M900,1960V{Y[3]+2}")
wx, wy, ww, wh = 430, 1590, 514, 380
defs.append(rad("wg", 690, 1780, 288, [(0,"#7fd0d8",.24),(1,"#7fd0d8",0)]))
d = f'<circle cx="690" cy="1780" r="290" fill="url(#wg)"/><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="16" fill="#0b1626"/><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="16" fill="none" stroke="#9fe0e0" stroke-opacity=".4" stroke-width="2"/><path d="M{wx},{wy+40}H{wx+ww}M{wx+158},{wy+40}V{wy+wh}" stroke="#9fe0e0" stroke-opacity=".2" stroke-width="2"/>'
d += "".join(f'<circle cx="{wx+24+i*19}" cy="{wy+20}" r="5.5" fill="{c_}"/>' for i,c_ in enumerate(("#e58578","#f0c274","#8fd3a8")))
kf("bl", "0%,to{opacity:.4}50%{opacity:1}", 2.4, "ease-in-out")
for i,nm in enumerate(("flux","sortflow","alphabetz")):
    yy = wy+82+i*50
    d += (f'<rect x="{wx+10}" y="{yy-25}" width="138" height="38" rx="8" fill="#1d3a4c"/>' if i == 0 else "")+mono(nm, wx+44, yy, 18, "#d7ecee")+f'<circle class="bl" style="animation-delay:-{i*.7}s" cx="{wx+27}" cy="{yy-6}" r="6" fill="#8fd3a8"/>'
r = random.Random(8); C3 = ["#8fd3c2","#ffdc94","#f0a98c","#b7c6e8"]
kf("ty", "0%,3%{transform:scaleX(0)}34%,93%{transform:scaleX(1);opacity:1}97%{transform:scaleX(1);opacity:0}to{transform:scaleX(0);opacity:0}", 12, "cubic-bezier(.4,0,.3,1)", "transform-box:fill-box;transform-origin:0 50%;")
for q,(tx,ty_,tw_,th) in enumerate(((wx+174,wy+56,158,150),(wx+344,wy+56,158,150),(wx+174,wy+218,328,148))):
    d += f'<rect x="{tx}" y="{ty_}" width="{tw_}" height="{th}" rx="9" fill="#12263a"/>'+mono("$ "+("npm run dev","npm test","cargo build")[q], tx+12, ty_+27, 16, "#8fd3a8")
    for li in range(6 if q<2 else 6):
        ind = r.choice([0,0,14,24]); lw = r.uniform(.35,.95)*(tw_-28-ind)
        d += f'<rect class="ty" style="animation-delay:{li*.5+q*2-12:.1f}s" x="{tx+13+ind}" y="{ty_+42+li*17}" width="{lw:.0f}" height="7" rx="3.5" fill="{r.choice(C3)}"/>'
L(3, d)
GP = 12; gx, gy = 850, 1660
css.append(f"@keyframes gm{{0%,4%{{transform:translate(0,40px) scale(.3);opacity:0}}14%{{transform:translate(-6px,-20px) scale(.9);opacity:.96}}34%{{transform:translate(-110px,-104px)}}60%{{transform:translate(-268px,-92px);opacity:.96}}68%{{transform:translate(-282px,-90px) scale(1.12);opacity:.96}}72%,to{{transform:translate(-282px,-90px) scale(.1);opacity:0}}}}.gm{{{FB}animation:gm {GP}s ease-in-out infinite}}")
css.append(f"@keyframes cr{{0%,20%{{transform:translate(0,0)}}58%,66%{{transform:translate(-206px,-150px)}}67.5%{{transform:translate(-206px,-150px) scale(.86)}}70%,73%{{transform:translate(-206px,-150px)}}92%,to{{transform:translate(0,0)}}}}.cr{{transform-box:fill-box;transform-origin:0 0;animation:cr {GP}s ease-in-out infinite}}")
css.append(f"@keyframes sk{{0%,69%{{transform:scale(.3);opacity:0}}71%{{opacity:1}}78%,to{{transform:scale(1.5);opacity:0}}}}.sk{{{FB}animation:sk {GP}s ease-out infinite}}")
css.append(f"@keyframes kl{{0%,77%{{opacity:0}}80%,95%{{opacity:1}}99%,to{{opacity:0}}}}.kl{{animation:kl {GP}s linear infinite}}")
g = f'<g class="gm"><path d="M{gx-40},{gy+50}V{gy-8}a40,43 0 0 1 80,0V{gy+50}q-10,-15 -20,0q-10,14 -20,0q-10,-14 -20,0q-10,14 -20,0Z" fill="#eef4ff"/><circle cx="{gx-14}" cy="{gy-10}" r="6" fill="#31405f"/><circle cx="{gx+14}" cy="{gy-10}" r="6" fill="#31405f"/><ellipse cx="{gx}" cy="{gy+6}" rx="5" ry="6.5" fill="#31405f"/>{mono(":3000", gx, gy+34, 20, "#5b6c93", anchor="middle")}</g>'
sx, sy = gx-282, gy-90
g += f'<path class="sk" d="'+"".join(f"M{sx+22*math.cos(q):.1f},{sy+22*math.sin(q):.1f}L{sx+44*math.cos(q):.1f},{sy+44*math.sin(q):.1f}" for q in [i*math.pi/5 for i in range(10)])+'" stroke="#fff4d6" stroke-width="5" stroke-linecap="round"/>'
g += f'<g class="kl">{mono("port 3000 is free", sx, sy+7, 20, "#a9ecc4", anchor="middle")}</g>'
g += f'<path class="cr" d="M806,1740v38l10,-9l7,16l8,-4l-7,-15h13Z" fill="#fff" stroke="#0b1626" stroke-width="2.5" stroke-linejoin="round"/>'
L(3, g+title("DevDeck", 64, 1672, 92)+body(["A desktop app that runs", "your projects and stops", "the ghost processes", "hogging their ports."], 67, 1724, 31))

# ================================================================== 4 network: FluX
slab(4, "network")
cable(4, f"M900,{Y[3]}V2214M100,2374V2446Q100,2460 86,2460H40Q26,2460 26,2474V{Y[4]+2}")
def laptop(x, y, scr):
    return f'<rect x="{x-112}" y="{y-150}" width="224" height="150" rx="12" fill="#0a1024"/><rect x="{x-112}" y="{y-150}" width="224" height="150" rx="12" fill="none" stroke="#a9cdf5" stroke-opacity=".5" stroke-width="2.5"/><rect x="{x-101}" y="{y-139}" width="202" height="128" rx="6" fill="#ffe3ab"/>{scr}<path d="M{x-138},{y}H{x+138}l-10,17h-256Z" fill="#c3d3ea"/><path d="M{x-138},{y}H{x+138}v5h-276Z" fill="#eaf2ff"/><path d="M{x-26},{y+3}h52" stroke="#8fa5c8" stroke-width="5" stroke-linecap="round"/>'
def icon_file(x,y,c,k=1): return f'<path transform="translate({x},{y}) scale({k})" d="M-15,-20H6L15,-11V20H-15Z" fill="#fff6e4"/><path transform="translate({x},{y}) scale({k})" d="M-8,-5H8M-8,3H8M-8,11H3" stroke="{c}" stroke-width="3"/>'
FC = ["#d98472","#3f8f9a","#8c78ad","#d9a24f","#3f8f9a"]
lx, rx, ly = 170, 830, 2360
kf("up", "0%{transform:scaleX(0)}92%{transform:scaleX(1)}98%,to{transform:scaleX(1)}", 10, "linear", "transform-box:fill-box;transform-origin:0 50%;")
scrA = f'<path d="M{lx-78},{ly-112}h46l9,11h40v62h-95Z" fill="#e0a552"/><path d="M{lx-78},{ly-90}h95v51h-95Z" fill="#f2bd68"/><path d="M{lx+48},{ly-52}v-48m-19,19l19,-19l19,19" stroke="#b5654f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
scrB = f'<path d="M{rx-78},{ly-112}h46l9,11h40v62h-95Z" fill="#e0a552"/><path d="M{rx-78},{ly-90}h95v51h-95Z" fill="#f2bd68"/><path d="M{rx+48},{ly-100}v48m-19,-19l19,19l19,-19" stroke="#3f8f7a" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
for i,x in enumerate((lx,rx)): defs.append(rad(f"ng{i}", x, ly-75, 210, [(0,LAMP,.36),(1,LAMP,0)]))
arc = f"M{lx+10},{ly-158}C{lx+130},{ly-292} {rx-130},{ly-292} {rx-10},{ly-158}"
f_ = f'<circle cx="{lx}" cy="{ly-75}" r="210" fill="url(#ng0)"/><circle cx="{rx}" cy="{ly-75}" r="210" fill="url(#ng1)"/>'+laptop(lx,ly,scrA)+laptop(rx,ly,scrB)
f_ += f'<path d="{arc}" fill="none" stroke="#fff0cf" stroke-opacity=".5" stroke-width="3" stroke-dasharray="1 13" stroke-linecap="round"/>'
css.append(f"@keyframes fl{{0%{{offset-distance:0%;opacity:0;transform:scale(.35)}}8%{{opacity:1}}16%{{transform:scale(1.15)}}84%{{transform:scale(1.15)}}93%{{opacity:1}}to{{offset-distance:100%;opacity:0;transform:scale(.35)}}}}.fl{{offset-path:path('{arc}');offset-rotate:0deg;animation:fl 9s linear infinite}}")
kf("rk", "0%,to{transform:rotate(-8deg)}50%{transform:rotate(8deg)}", 3.4, "ease-in-out")
for k in range(5): f_ += f'<g class="fl" style="animation-delay:-{k*1.8:.1f}s"><g class="rk" style="animation-delay:-{k*.7:.1f}s">{icon_file(0,0,FC[k])}</g></g>'
# the server has nothing to do, so it sleeps
sv = 500; f_ += f'<rect x="{sv-52}" y="2252" width="104" height="108" rx="10" fill="#12203c"/><rect x="{sv-52}" y="2252" width="104" height="108" rx="10" fill="none" stroke="#a9cdf5" stroke-opacity=".4" stroke-width="2.5"/><path d="M{sv-52},2288h104M{sv-52},2324h104" stroke="#a9cdf5" stroke-opacity=".3" stroke-width="2.5"/><path d="M{sv-28},2270q8,8 16,0M{sv+12},2270q8,8 16,0" stroke="#cfe0fa" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="{sv+34}" cy="2306" r="4" fill="#4f6a96"/><circle cx="{sv+34}" cy="2342" r="4" fill="#4f6a96"/><path d="M{sv-36},2306h40M{sv-36},2342h40" stroke="#33507e" stroke-width="5" stroke-linecap="round"/>'
kf("zz", "0%{transform:translate(0,0) scale(.5);opacity:0}25%{opacity:.95}to{transform:translate(22px,-44px) scale(1.1);opacity:0}", 4.8, "linear", FB)
f_ += "".join(f'<path class="zz" style="animation-delay:-{k*1.6:.1f}s" d="{BODY.path("z", sv+44, 2246, 34)}" fill="#dbe8ff"/>' for k in range(3))
L(4, f_+title("FluX", 500, 2462, 92, anchor="middle")+body(["Sends files straight from one device to another.", "The server gets to sleep."], 500, 2512, 31, anchor="middle"))

# ================================================================== 5 algorithm: three projects side by side
slab(5, "algorithm")
F5 = Y[5]
cable(5, f"M26,{Y[4]}V{F5-36}Q26,{F5-22} 40,{F5-22}H636Q650,{F5-22} 650,{F5-8}V{F5+2}")
vals = [5,2,8,1,7,3,6,4]; order = list(range(8)); frames = [order[:]]
def qs(lo, hi):
    if lo >= hi: return
    pv = vals[order[hi]]; i = lo
    for j in range(lo, hi):
        if vals[order[j]] < pv:
            if i != j: order[i], order[j] = order[j], order[i]; frames.append(order[:])
            i += 1
    if i != hi: order[i], order[hi] = order[hi], order[i]; frames.append(order[:])
    qs(lo, i-1); qs(i+1, hi)
qs(0, 7)
CO = ["#f3c08a","#eda07f","#e58578","#d9737f","#c2688d","#a5659b","#8569a6","#7a86cc"]
S0, SW, FL = 74, 31, F5-72; sf = ""; N_ = len(frames); span = 74
for i in range(8): sf += f'<rect x="{S0-14+i*SW}" y="{FL}" width="28" height="26" rx="4" fill="#0b2c38"/>'+mono(str(i), S0+i*SW, FL+19, 16, "#8fc9cc", anchor="middle")
for idx, v in enumerate(vals):
    q = ""
    for fi, fr_ in enumerate(frames):
        px = (fr_.index(idx)-idx)*SW; t0 = span*fi/(N_-1); hold = span/(N_-1)*.45
        q += f"{t0:.1f}%,{(t0+hold if fi<N_-1 else 90):.1f}%{{transform:translateX({px}px)}}"
    css.append(f"@keyframes c{idx}{{{q}to{{transform:translateX(0)}}}}.c{idx}{{animation:c{idx} 15s ease-in-out infinite}}")
    h = 26+v*18; x = S0+idx*SW
    sf += f'<g class="c{idx}"><rect x="{x-12}" y="{FL-6-h}" width="24" height="{h}" rx="5" fill="{CO[v-1]}"/>'+mono(str(v), x, FL-h+14, 15, "#1b2440", anchor="middle")+'</g>'
TX = [(41,"SortFlow",["Watch quicksort, merge", "sort and heap sort work."]),(374,"GoalGains",["Calories and macros,", "tracked on Android."]),(707,"AlphaBetz",["Rewrites your sentence", "in any English tense."])]
L(5, sf+title(TX[0][1], TX[0][0], 2726, 58)+body(TX[0][2], TX[0][0]+1, 2764, 25))
rc = (500, 2918); gg = f'<circle cx="{rc[0]}" cy="{rc[1]}" r="96" fill="#0b2c38" fill-opacity=".6"/>'
for k,(R,cc,pc) in enumerate(((80,"#f2a48d",.72),(59,"#ffd58c",.58),(38,"#8fdcc8",.84))):
    C = 2*math.pi*R
    css.append(f"@keyframes gr{k}{{0%,to{{stroke-dashoffset:{C:.0f}}}42%,76%{{stroke-dashoffset:{C*(1-pc):.0f}}}}}.gr{k}{{animation:gr{k} 11s ease-in-out infinite;animation-delay:-{k*.35}s}}")
    gg += f'<circle cx="{rc[0]}" cy="{rc[1]}" r="{R}" fill="none" stroke="{cc}" stroke-opacity=".2" stroke-width="16"/><circle class="gr{k}" cx="{rc[0]}" cy="{rc[1]}" r="{R}" fill="none" stroke="{cc}" stroke-width="16" stroke-linecap="round" stroke-dasharray="{C:.0f}" stroke-dashoffset="{C:.0f}" transform="rotate(-90 {rc[0]} {rc[1]})"/>'
L(5, gg+title(TX[1][1], TX[1][0], 2726, 58)+body(TX[1][2], TX[1][0]+1, 2764, 25))
ab = '<rect x="706" y="2824" width="262" height="188" rx="14" fill="#0b2c38"/><path d="M706,2914H968" stroke="#8fc9cc" stroke-opacity=".25" stroke-width="2"/>'+mono("I write code.", 724, 2876, 21, "#cfe9ea")
kf("sy", "to{transform:rotate(360deg)}", 9, "linear", FB)
SN = [("I wrote code.","past simple"),("I am writing code.","present continuous"),("I will write code.","future simple"),("I have written code.","present perfect")]
for k,(a,b) in enumerate(SN):
    p0 = k*25; css.append(f"@keyframes s{k}{{"+(f"0%,{p0}%{{opacity:0;transform:translateY(12px)}}" if k else "0%{opacity:0;transform:translateY(12px)}")+f"{p0+3}%,{p0+21}%{{opacity:1;transform:translateY(0)}}{p0+24}%,to{{opacity:0;transform:translateY(-12px)}}}}.s{k}{{opacity:0;animation:s{k} 14s ease-in-out infinite}}")
    ab += f'<g class="s{k}">{mono(a, 724, 2960, 19.5, LAMP)}{mono(b, 724, 2991, 16, "#8fc9cc")}</g>'
ab += '<circle cx="934" cy="2914" r="17" fill="#e07f6c"/><path d="M934,2905v17m-7,-7l7,7l7,-7" stroke="#fff" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
L(5, ab+title(TX[2][1], TX[2][0], 2726, 58)+body(TX[2][2], TX[2][0]+1, 2764, 25))

# ================================================================== 6 engine: Blue Signal
slab(6, "engine")
hz = 3400; vp = 640; gl = ""
for i in range(-16,17): gl += f"M{vp+i*26},{hz}L{vp+i*190},{Y[6]}"
yy, st_ = hz+6, 8
while yy < Y[6]: gl += f"M0,{yy:.0f}H1000"; yy += st_; st_ *= 1.34
defs.append(grad("gd", hz, Y[6], [(0,"#6fd3df",.05),(1,"#6fd3df",.42)])); defs.append(grad("fl6", hz-4, Y[6], [(0,"#0b2f45"),(1,"#07243a")]))
defs.append(rad("tg", 650, 3480, 330, [(0,LAMP,.28),(.5,"#7fd6d8",.09),(1,"#7fd6d8",0)]))
e = f'<rect y="{hz}" width="1000" height="{Y[6]-hz}" fill="url(#fl6)"/><path d="{gl}" stroke="url(#gd)" stroke-width="2" fill="none"/><circle cx="650" cy="3480" r="330" fill="url(#tg)"/>'
bx, base = 650, 3608; seg = [(124,104),(103,96),(84,90),(67,84),(50,76)]; y = base; gh = ""
e += f'<ellipse cx="{bx}" cy="{base+4}" rx="170" ry="26" fill="#04182a" fill-opacity=".6"/>'
sel = ""
for k,(w,h) in enumerate(seg):
    w2 = seg[k+1][0] if k < 4 else 32; tp = y-h
    if k < 2:
        e += f'<path d="M{bx-w},{y}L{bx-w2},{tp}H{bx+w2}L{bx+w},{y}Z" fill="#23495c"/><path d="M{bx-w},{y}L{bx-w2},{tp}H{bx+w2}L{bx+w},{y}M{bx-w},{y}L{bx+w2},{tp}M{bx+w},{y}L{bx-w2},{tp}" fill="none" stroke="#9cc9cf" stroke-width="7.5" stroke-linejoin="round"/><path d="M{bx-w-7},{y}H{bx+w+7}" stroke="#d9c3a0" stroke-width="12" stroke-linecap="round"/>'+"".join(f'<circle cx="{bx+q*(w+w2)*.26:.0f}" cy="{y-h*.5:.0f}" r="8.5" fill="{LAMP}"/>' for q in (-1,0,1))
    else:
        gh += f"M{bx-w},{y}L{bx-w2},{tp}H{bx+w2}L{bx+w},{y}ZM{bx-w},{y}L{bx+w2},{tp}M{bx+w},{y}L{bx-w2},{tp}"
        if k == 2:
            a,b,c_,d_ = bx-w-16, bx+w+16, tp-10, y-8; q = 20
            sel = f"M{a},{c_+q}V{c_}H{a+q}M{b-q},{c_}H{b}V{c_+q}M{b},{d_-q}V{d_}H{b-q}M{a+q},{d_}H{a}V{d_-q}"
    y = tp
ty = base-200
kf("pu", "0%{transform:scale(.1);opacity:0}12%{opacity:.9}to{transform:scale(1);opacity:0}", 7.5, "linear", "transform-box:fill-box;transform-origin:50% 100%;")
kf("se", "0%,to{opacity:.45}50%{opacity:1}", 2.8, "ease-in-out")
e += f'<path d="M{bx-91},{ty}H{bx+91}" stroke="#d9c3a0" stroke-width="12" stroke-linecap="round"/><path d="{gh}" fill="none" stroke="#a9e4e8" stroke-opacity=".6" stroke-width="3" stroke-dasharray="7 9" stroke-linejoin="round"/><path class="se" d="{sel}" fill="none" stroke="#f2a26e" stroke-width="5"/>'
for k in range(3): e += f'<path class="pu" style="animation-delay:-{k*2.5}s" d="M{bx-200},{ty-12}A200,200 0 0 1 {bx+200},{ty-12}" fill="none" stroke="{LAMP}" stroke-width="5" stroke-linecap="round"/>'
e += f'<path d="M{bx},{ty}v-34" stroke="#d9c3a0" stroke-width="7"/><circle class="bl" cx="{bx}" cy="{ty-38}" r="12" fill="#fff1c4"/>'
ax, ay = 116, 3612
e += f'<g stroke-width="6" stroke-linecap="round" fill="none"><path d="M{ax},{ay}V{ay-62}" stroke="#8fd3a8"/><path d="M{ax},{ay}l54,20" stroke="#e58578"/><path d="M{ax},{ay}l-42,24" stroke="#8fb6ff"/></g>'+mono("Y",ax-6,ay-72,20,"#8fd3a8")+mono("X",ax+62,ay+30,20,"#e58578")+mono("Z",ax-64,ay+32,20,"#8fb6ff")
cable(6, f"M650,{Y[5]}V3160M650,{Y[6]-46}V{Y[6]+2}")
L(6, e+title("Blue Signal", 64, 3222, 92)+body(["A factory game I'm building", "in Unity. You crash on an", "ocean planet and build a", "tower to call home."], 67, 3274, 31))

# ================================================================== 7 silicon: Huntress CTF, one pin per solved challenge
slab(7, "silicon")
cx, cy, hs = 278, 3990, 92; r = random.Random(65); tr_ = ""; led = []; pads = ""
sides = [("t",17),("l",16),("b",16),("r",16)]
for sd, cnt in sides:
    for i in range(cnt):
        o = (i-(cnt-1)/2); off = o*10.6; m = abs(o)/((cnt-1)/2)
        fan = o*15.5; reach = {"t":(150,96),"b":(150,104),"l":(166,120),"r":(150,104)}[sd]
        ln = reach[0]-(reach[0]-reach[1])*(m**1.5)+(i%2)*20-6
        dg = abs(fan-off); a0 = 14+(1-m)*26
        if sd in "tb":
            q = -1 if sd == "t" else 1; x0, y0 = cx+off, cy+q*hs; x1, y1 = x0, y0+q*a0; x2, y2 = cx+fan, y1+q*dg; x3, y3 = x2, max(min(cy+q*(hs+ln), Y[7]-26), Y[6]+84)
            if (y3-y2)*q < 4: y3 = y2+q*4
            pads += f'<rect x="{n(x0-3)}" y="{n(y0-(9 if q<0 else 0))}" width="6" height="9" fill="#d9c3a0"/>'
        else:
            q = -1 if sd == "l" else 1; x0, y0 = cx+q*hs, cy+off; x1, y1 = x0+q*a0, y0; x2, y2 = x1+q*dg, cy+fan; x3, y3 = max(x2+q*4 if q>0 else 0, cx+q*(hs+ln)) if q>0 else min(x2-4, cx-hs-ln), y2
            x3 = max(x3, 22)
            pads += f'<rect x="{n(x0-(9 if q<0 else 0))}" y="{n(y0-3)}" width="9" height="6" fill="#d9c3a0"/>'
        tr_ += f"M{n(x0)},{n(y0)}L{n(x1)},{n(y1)}L{n(x2)},{n(y2)}L{n(x3)},{n(y3)}"; led.append((x3,y3))
assert len(led) == 65
bgd = ""
for i in range(20):
    x, y = r.uniform(520,1000), Y[6]+60+i*26; q = r.choice([-1,1]); bgd += f"M1000,{y:.0f}H{x+60:.0f}l-22,{q*22}H{x-30:.0f}"
defs.append(rad("cg", cx, cy, 300, [(0,LAMP,.3),(.5,"#6fe0b8",.1),(1,"#6fe0b8",0)]))
kf("ld", "0%,30%,to{opacity:.62}8%{opacity:1}", 6.5, "ease-in-out")
c7 = f'<path d="{bgd}" fill="none" stroke="#1d6a58" stroke-opacity=".28" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="280" fill="url(#cg)"/><path d="{tr_}" fill="none" stroke="#3c9b7f" stroke-width="3.2" stroke-linejoin="round"/>{pads}'
for i,(x,y) in enumerate(led):
    c7 += f'<circle cx="{n(x)}" cy="{n(y)}" r="8.5" fill="{LAMP}" opacity=".22"/><circle class="ld" style="animation-delay:-{6.5-i*.1:.1f}s" cx="{n(x)}" cy="{n(y)}" r="5" fill="#ffe9b4"/>'
c7 += f'<rect x="{cx-hs}" y="{cy-hs}" width="{2*hs}" height="{2*hs}" rx="12" fill="#0a1024"/><rect x="{cx-hs+10}" y="{cy-hs+10}" width="{2*hs-20}" height="{2*hs-20}" rx="7" fill="none" stroke="#8fd3c2" stroke-opacity=".35" stroke-width="2"/><circle cx="{cx-hs+24}" cy="{cy-hs+24}" r="5" fill="#8fd3c2" fill-opacity=".6"/>'
css.append("@keyframes fw{from{transform:skewY(-4deg) scaleX(1)}to{transform:skewY(6deg) scaleX(.93)}}.fw{transform-box:fill-box;transform-origin:0 50%;animation:fw 3.4s ease-in-out infinite alternate}")
c7 += f'<path d="M{cx-34},{cy+34}V{cy-52}" stroke="#e8d3b4" stroke-width="7" stroke-linecap="round"/><path class="fw" d="M{cx-31},{cy-50}q22,-11 42,0t40,0l-12,24l12,24q-20,11 -40,0t-42,0Z" fill="#e2735f"/>'+mono("65/65", cx, cy+68, 24, "#a8ecd6", anchor="middle")
L(7, c7+title("Huntress CTF", 566, 3930, 74)+body(["All 65 challenges solved,", "one light for each. 35th", "of 6,951 teams, with", "team Zero_Day."], 569, 3980, 31))
top = min(y for x,y in led if abs(x-cx) < 3)
cable(7, f"M650,{Y[6]}V{Y[6]+32}Q650,{Y[6]+46} 636,{Y[6]+46}H{cx+14}Q{cx},{Y[6]+46} {cx},{Y[6]+60}V{top:.0f}M650,{Y[6]+46}H960Q974,{Y[6]+46} 974,{Y[6]+60}V{Y[7]+2}")

import json
ICONS = json.loads((HERE/"icons.json").read_text())
SOFT = "#f7ead6"          # near-black logos are drawn in cream
TINT = dict(react="#6fd9f5", typescript="#5f9fee", javascript="#f3dd62", nodedotjs="#7fc56b", tailwindcss="#3ec8e2", prisma="#c5d0ee", postgresql="#86a3fa",
    tauri="#55d6e4", kotlin="#a78bff", jetpackcompose="#7fb0ff", android="#67dd9d", firebase="#ff935a", python="#85b8ea", supabase="#62d9a5",
    mongodb="#74c871", mysql="#86b8de", php="#abb0e4", vite="#b98aff", html5="#f58158", css="#ab8bdc", git="#f47a58", youtube="#f4705f")
def icon(k, cx, cy, size, fill=None):
    i = ICONS[k]; b = i.get("box", 24); q = size/b
    return f'<path transform="translate({n(cx-size/2)},{n(cy-size/2)}) scale({q:.3f})" fill="{fill or TINT.get(k, SOFT)}" d="{i["d"]}"/>'

# ================================================================== 8 node_modules: the tools, on two conveyor belts
A = Y[7]; slab(8, "node_modules"); cable(8, f"M974,{A}V{Y[8]+2}")
BELT = [("react nextdotjs typescript javascript nodedotjs tailwindcss prisma postgresql rust tauri unity kotlin jetpackcompose android".split(), A+400, -1),
        ("openjdk firebase python supabase mongodb mysql express socketdotio webrtc vite php html5 css git".split(), A+594, 1)]
PITCH, CW, CH, SPEED = 168, 138, 138, 34
defs.append(rad("wh", 330, A+300, 620, [(0,LAMP,.2),(.55,"#ffb877",.07),(1,"#ffb877",0)]))
defs.append(grad("bm", 0, 1, [(0,"#8ff0c4",.55),(1,"#8ff0c4",0)]))
pk = f'<circle cx="330" cy="{A+300}" r="620" fill="url(#wh)"/>'
pk += title("Built with", 64, A+138, 92)+body(["The tools inside my projects,", "always on the move."], 500, A+100, 31)
SX = 770                                   # the scanner on the top belt
for b, (names, by, way) in enumerate(BELT):
    span = PITCH*len(names); dur = span/SPEED; one = ""
    for i, k in enumerate(names):
        x, y = i*PITCH, by-CH; nm = ICONS[k]["name"]; cx_ = x+CW/2
        one += (f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="11" fill="#151b3c"/><path d="M{x},{y+24}V{y+11}a11,11 0 0 1 11,-11H{x+CW-11}a11,11 0 0 1 11,11V{y+24}Z" fill="#2a3163"/>'
                f'<rect x="{n(cx_-19)}" y="{y+8}" width="38" height="8" rx="4" fill="#0b1028"/><rect x="{x+1}" y="{y+1}" width="{CW-2}" height="{CH-2}" rx="10" fill="none" stroke="#a9b6f0" stroke-opacity=".3" stroke-width="2"/>'
                +icon(k, cx_, y+66, 78 if k == "mysql" else 60)+body([nm], cx_, y+124, 24, anchor="middle"))
    a, z = (0, -span) if way < 0 else (-span, 0)
    css.append(f"@keyframes b{b}{{from{{transform:translateX({a}px)}}to{{transform:translateX({z}px)}}}}.b{b}{{animation:b{b} {dur:.2f}s linear infinite}}")
    beam = ""
    if b == 0:                              # back half of the scanner, behind the crates
        beam = f'<path d="M{SX-52},{by}V{by-190}H{SX+52}V{by}" fill="none" stroke="#2b1b33" stroke-width="16" stroke-linejoin="round"/>'
    copies = f'<g id="c{b}">{one}</g><use href="#c{b}" x="{span}"/>'
    pk += beam+f'<g class="b{b}">{copies}</g>'
    if b == 0:
        T_ = PITCH/SPEED; off = ((SX-CW/2) % PITCH)/SPEED        # a crate is under the lamp every T_ seconds
        css.append(f"@keyframes sc{{0%,100%{{opacity:1}}26%,76%{{opacity:.12}}}}.sc{{animation:sc {T_:.4f}s ease-in-out -{off:.3f}s infinite}}")
        pk += (f'<g class="sc"><path d="M{SX-24},{by-184}H{SX+24}L{SX+66},{by}H{SX-66}Z" fill="#8ff0c4" fill-opacity=".2"/></g>'
               f'<path d="M{SX-84},{by+6}V{by-196}a14,14 0 0 1 14,-14H{SX+70}a14,14 0 0 1 14,14V{by+6}" fill="none" stroke="#3a2340" stroke-width="20"/><path d="M{SX-84},{by+6}V{by-196}a14,14 0 0 1 14,-14H{SX+70}a14,14 0 0 1 14,14V{by+6}" fill="none" stroke="#d9a07c" stroke-opacity=".5" stroke-width="3"/>'
               f'<rect x="{SX-40}" y="{by-224}" width="80" height="34" rx="9" fill="{INK}"/><path class="sc" d="M{SX-11},{by-207}l8,8l15,-16" fill="none" stroke="#8ff0c4" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>')
    # belt: the ticks move at exactly the speed of the crates
    css.append(f"@keyframes t{b}{{to{{stroke-dashoffset:{42 if way<0 else -42}}}}}.t{b}{{animation:t{b} {42/SPEED:.4f}s linear infinite}}")
    pk += f'<rect x="-2" y="{by}" width="1004" height="30" fill="#1a1230"/><path d="M-2,{by+1.5}H1002" stroke="#d9a07c" stroke-opacity=".55" stroke-width="3"/><path class="t{b}" d="M-42,{by+16}H1042" stroke="#e8b48c" stroke-opacity=".38" stroke-width="7" stroke-dasharray="14 28"/>'
L(8, pk)

# ================================================================== 9 docs: one book per project
B_ = Y[8]; slab(9, "docs"); cable(9, f"M974,{B_}V{Y[9]+2}")
defs.append(rad("bk", 500, B_+390, 620, [(0,LAMP,.2),(.6,"#7f9fe0",.08),(1,"#7f9fe0",0)]))
SH = Y[9]-34                               # top of the shelf board
L(9, f'<circle cx="500" cy="{B_+390}" r="620" fill="url(#bk)"/><rect x="-2" y="{SH}" width="1004" height="16" fill="#7a4d45"/><rect x="-2" y="{SH+16}" width="1004" height="20" fill="#4b2f3a"/><path d="M-2,{SH+1.5}H1002" stroke="#f0b98f" stroke-opacity=".5" stroke-width="3"/>')
L("9-docs", title("How it works", 64, B_+138, 92)+body(["Pick a book to see", "how it was built."], 612, B_+100, 31))
BOOKS = [("9a-wakemeup","WakeMeUp","#6d4a80",322,["kotlin","jetpackcompose"]),("9b-devdeck","DevDeck","#1f6a72",296,["rust","tauri"]),("9c-flux","FluX","#2f6bab",334,["nextdotjs","webrtc"]),
         ("9d-bluesignal","Blue Signal","#24506b",312,["unity"]),("9e-sortflow","SortFlow","#b5597a",290,["javascript","css"]),("9f-goalgains","GoalGains","#c96a55",326,["openjdk","firebase"]),("9g-alphabetz","AlphaBetz","#4a54a0",304,["react","vite"])]
BW = 1000/7
for i, (f, nm, col, h, ic) in enumerate(BOOKS):
    x0 = i*BW+5; w = BW-10; y = SH-h; mx = x0+w/2; g = i*2.0
    css.append(f"@keyframes u{i}{{0%,18%,100%{{transform:translateY(0)}}7%,11%{{transform:translateY(-20px)}}}}.u{i}{{animation:u{i} 14s cubic-bezier(.45,0,.35,1) -{(14-g)%14:.1f}s infinite}}")
    defs.append(f'<linearGradient id="sp{i}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".34"/><stop offset=".16" stop-color="#fff" stop-opacity=".13"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient>')
    sz = min(60, 60*(h-150)/TITLE.width(nm, 60)); ty_ = y+46
    bk = (f'<path d="M{n(x0)},{SH}V{y+9}q0,-9 9,-9H{n(x0+w-9)}q9,0 9,9V{SH}Z" fill="{col}"/><path d="M{n(x0)},{SH}V{y+9}q0,-9 9,-9H{n(x0+w-9)}q9,0 9,9V{SH}Z" fill="url(#sp{i})"/>'
          f'<path d="M{n(x0)},{y+24}h{n(w)}m0,8h-{n(w)}M{n(x0)},{SH-100}h{n(w)}m0,8h-{n(w)}" stroke="{LAMP}" stroke-opacity=".6" stroke-width="2.6"/>'
          f'<path transform="translate({n(mx)},{n(ty_)}) rotate(90)" fill="{CREAM}" d="{TITLE.path(nm, 0, sz*.27, sz)}"/>'
          +"".join(icon(q_, mx+(j-(len(ic)-1)/2)*50, SH-46, 36, SOFT) for j,q_ in enumerate(ic)))
    L(f, f'<g class="u{i}">{bk}</g>')

# ================================================================== 10 logs: two posts, straight off the printer
C_ = Y[9]; slab(10, "logs"); cable(10, f"M974,{C_}V{Y[10]+2}")
css.append("@keyframes pr{from{transform:translateY(-9px)}to{transform:translateY(7px)}}.pr{animation:pr 5.2s ease-in-out infinite alternate}.pr2{animation:pr 6.1s ease-in-out -2.4s infinite alternate}")
POST = [("10a-post", 26, "pr", ["Why I built an", "ultra-lightweight Rust", "and Tauri desktop", "command center"]), ("10b-post", 508, "pr2", ["How I built a", "zero-install P2P file", "transfer engine", "in the browser"])]
for f, x, cl, ln in POST:
    w = 446; y0, y1 = C_+80, Y[10]-26; z = "".join(f"l-{w/20:.1f},{'-9' if q%2 else '9'}" for q in range(20))
    bars = "".join(f'<rect x="{x+34}" y="{yy}" width="{w-68}" height="25" fill="#d3e5d6"/>' for yy in range(C_+104, y1-20, 50))
    holes = "".join(f'<circle cx="{x+q}" cy="{yy}" r="5.5" fill="#22305a"/>' for q in (17, w-17) for yy in range(C_+94, y1-4, 25))
    pp = f'<path d="M{x},{y0-20}H{x+w}V{y1}{z}Z" fill="#fbf1de"/>{bars}<path d="M{x+34},{y0-20}V{y1}M{x+w-34},{y0-20}V{y1}" stroke="#b9a98d" stroke-width="2" stroke-dasharray="4 6"/>{holes}'
    pp += body(ln, x+52, C_+136, 30, "#1d2547", lead=1.24)+icon("devdotto", x+68, y1-32, 32, "#1d2547")+body(["Read it on DEV"], x+96, y1-24, 24, "#41507e")
    L(f, f'<rect x="{x-12}" y="{C_+56}" width="{w+24}" height="30" rx="8" fill="#0f1530"/>')
    defs.append(f'<clipPath id="cp{x}"><rect x="{x-12}" y="{C_+76}" width="{w+24}" height="400"/></clipPath>')
    L(f, f'<g clip-path="url(#cp{x})"><g class="{cl}">{pp}</g></g><rect x="{x-12}" y="{C_+56}" width="{w+24}" height="24" rx="8" fill="#0f1530"/><path d="M{x+4},{C_+58}H{x+w-4}" stroke="#a9b6f0" stroke-opacity=".3" stroke-width="2"/><circle class="se" cx="{x+w-12}" cy="{C_+68}" r="4.5" fill="#8ff0c4"/>')

# ================================================================== 11 ports: where to find me
D_ = Y[10]; slab(11, "ports")
BUS = D_+262
defs.append(rad("pt", 500, BUS+60, 640, [(0,LAMP,.24),(.55,"#ff9f8a",.08),(1,"#ff9f8a",0)]))
L(11, f'<circle cx="500" cy="{BUS+60}" r="640" fill="url(#pt)"/><rect x="-1" y="{Y[11]-18}" width="1002" height="20" fill="{INK}"/>')
PORT = [("11a-portfolio","home"),("11b-linkedin","linkedin"),("11c-dev","devdotto"),("11d-youtube","youtube"),("11e-x","x"),("11f-email","mail")]
PW = 1000/6; drops = "".join(f"M{n((i+.5)*PW)},{BUS}V{BUS+34}" for i in range(6))
cable(11, f"M974,{D_}V{BUS-14}Q974,{BUS} 960,{BUS}H{n(PW/2)}{drops}")
L("11-ports", title("Open ports", 64, D_+138, 92)+body(["Software engineer from Sri Lanka. Full stack developer", "at W3S Solutions, final-year Computer Science student."], 67, D_+182, 29, lead=1.3))
for i, (f, k) in enumerate(PORT):
    mx = (i+.5)*PW; y = BUS+34; w = 126; rr_ = random.Random(i+40)
    for q in (0,1):
        fr = sorted(rr_.sample(range(4,96,4), 6)); s_ = "0%{opacity:.25}"+"".join(f"{a}%{{opacity:{1 if j%2==0 else .25}}}" for j,a in enumerate(fr))+"100%{opacity:.25}"
        css.append(f"@keyframes l{i}{q}{{{s_}}}.l{i}{q}{{animation:l{i}{q} {3.4+q*1.3+i*.37:.2f}s steps(1,end) infinite}}")
    pt = (f'<rect x="{n(mx-w/2)}" y="{y}" width="{w}" height="146" rx="13" fill="#151b3c"/><rect x="{n(mx-w/2+1)}" y="{y+1}" width="{w-2}" height="144" rx="12" fill="none" stroke="#d6b7ea" stroke-opacity=".38" stroke-width="2"/>'
          f'<path d="M{n(mx-26)},{y+40}V{y+8}H{n(mx+26)}V{y+40}Z" fill="#060a1a"/><path d="M{n(mx-20)},{y-6}h40v36h-40Z" fill="#e8d3b4"/><path d="M{n(mx-8)},{y-18}h16v14h-16Z" fill="#c9ad86"/><path d="M{n(mx-12)},{y+30}v-12m8,12v-12m8,12v-12m8,12v-12" stroke="#a5824f" stroke-width="3"/>'
          f'<circle class="l{i}0" cx="{n(mx-45)}" cy="{y+20}" r="6" fill="#8ff0c4"/><circle class="l{i}1" cx="{n(mx+45)}" cy="{y+20}" r="6" fill="{LAMP}"/>'
          +icon(k, mx, y+92, 58, SOFT)+body([ICONS[k]["name"]], mx, y+184, 28, anchor="middle"))
    L(f, pt)

# ================================================================== browser: the portfolio's real 3D room, playing in a window
# (drawn in its own space, well below the rest; its tiles go between the desk and the app floor)
E_ = 8000; EH = 252; VX, VW = 40, 881.8; VH = VW*9/16; EF = 78; E2 = E_+EH+VH; E3 = E2+EF
defs.append(grad("rm12", E_, E3, [(0,"#1b1e47"),(1,"#332a5e")])); defs.append(rad("rl", 480, E_+EH+200, 700, [(0,"#8f6bff",.3),(.6,"#6d5bff",.08),(1,"#6d5bff",0)]))
L(12, f'<rect x="-1" y="{E_-1}" width="1002" height="{E3-E_+2:.1f}" fill="url(#rm12)"/><rect y="{E_}" width="1000" height="{E3-E_:.1f}" fill="url(#dots)"/><circle cx="480" cy="{E_+EH+200}" r="700" fill="url(#rl)"/>')
Y.append(E3); Yb, Y[11] = Y[11], E_; slab(12, "browser"); Y[11] = Yb; Y.pop()
cable(12, f"M826,{E_}V{E_+32}Q826,{E_+46} 840,{E_+46}H960Q974,{E_+46} 974,{E_+60}V{E2+34:.1f}Q974,{E2+48:.1f} 960,{E2+48:.1f}H840Q826,{E2+48:.1f} 826,{E2+62:.1f}V{E3+2:.1f}")
WB = "#0d1130"; by_ = E_+194; vb = E2+15
rm = (f'<path d="M{VX-8},{E_+EH+4}V{by_+16}a16,16 0 0 1 16,-16H{VX+VW-8:.1f}a16,16 0 0 1 16,16V{vb-12:.1f}a12,12 0 0 1 -12,12H{VX+4}a12,12 0 0 1 -12,-12Z" fill="{WB}"/>'
      f'<path d="M{VX-8},{E_+EH+4}V{by_+16}a16,16 0 0 1 16,-16H{VX+VW-8:.1f}a16,16 0 0 1 16,16V{vb-12:.1f}a12,12 0 0 1 -12,12H{VX+4}a12,12 0 0 1 -12,-12Z" fill="none" stroke="#a99bff" stroke-opacity=".42" stroke-width="2"/>')
rm += "".join(f'<circle cx="{66+i*27}" cy="{by_+29}" r="8" fill="{c}"/>' for i,c in enumerate(("#e2735f","#f0bf69","#7fd0a0")))
rm += f'<rect x="250" y="{by_+10}" width="462" height="38" rx="19" fill="#1d2350"/><path d="M276,{by_+27}v-4a6,6 0 0 1 12,0v4" fill="none" stroke="#9fdcb8" stroke-width="2.6"/><rect x="273" y="{by_+27}" width="18" height="13" rx="3" fill="#9fdcb8"/>'+mono("upendradasanayaka.com", 306, by_+36, 23, "#e6e9fb")
rm += f'<path d="M868,{by_+20}h22m-22,9h22m-22,9h22" stroke="#8d95c4" stroke-width="3" stroke-linecap="round"/>'
L(12, rm); L("1a-room", title("This is my room", 64, E_+138, 92)+body(["My portfolio is", "a 3D room. Walk in."], 672, E_+106, 31))

T_1 = lambda name, k: (name, 0, Y[k-1], W, Y[k]-Y[k-1], [k])
TILES = [T_1("1-desk",1), T_1("2-wakemeup",2), T_1("3-devdeck",3), T_1("4-flux",4),
    ("5a-sortflow",0,Y[4],333.33,480,[5]), ("5b-goalgains",333.33,Y[4],333.34,480,[5]), ("5c-alphabetz",666.67,Y[4],333.33,480,[5]),
    T_1("6-bluesignal",6), T_1("7-ctf",7), T_1("8-tools",8), ("9-docs",0,B_,W,190,[9,"9-docs"])]
TILES += [(b[0], i*BW, B_+190, BW, Y[9]-B_-190, [9,b[0]]) for i,b in enumerate(BOOKS)]
TILES += [("10a-post",0,C_,W/2,Y[10]-C_,[10,"10a-post"]), ("10b-post",W/2,C_,W/2,Y[10]-C_,[10,"10b-post"]), ("11-ports",0,D_,W,232,[11,"11-ports"])]
TILES += [("1a-room",0,E_,W,EH,[12,"1a-room"]), ("1b-left",0,E_+EH,VX,VH,[12]), ("1c-right",VX+VW,E_+EH,78,VH,[12]), ("1d-foot",0,E2,W,EF,[12])]
TILES += [(p_[0], i*PW, D_+232, PW, Y[11]-D_-232, [11,p_[0]]) for i,p_ in enumerate(PORT)]
def write(out):
    out.mkdir(parents=True, exist_ok=True); tot = 0
    alld = {re.search(r'id="([^"]+)"', d_).group(1): d_ for d_ in defs if d_}
    for name, x, y, w, h, ks in TILES:
        parts = [s_ for q,s_ in layers if q in ks]
        if name[0] == "5":   # keep only this column's own drawing
            keep = {"5a":0,"5b":1,"5c":2}[name[:2]]; own = [p_ for p_ in parts if any(f'd="{TITLE.path(t_[1], t_[0], 2726, 58)}"' in p_ for t_ in TX)]
            parts = [p_ for p_ in parts if p_ not in own or p_ is own[keep]]
        g_ = "".join(parts)
        need = set(re.findall(r'url\(#([^)]+)\)', g_)); cl = {c for m in re.findall(r'class="([^"]+)"', g_) for c in m.split()}
        st = "".join(c for c in css if cl & set(re.findall(r"\}\.([a-z0-9]+)\{", c)))+"@media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}"
        t_ = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{n2(x)} {n2(y)} {n2(w)} {n2(h)}" width="{n2(w)}" height="{n2(h)}"><style>{st}</style><defs>{"".join(alld[i] for i in alld if i in need)}</defs>{g_}</svg>\n'
        (out/f"{name}.svg").write_text(t_, encoding="utf-8"); tot += len(t_)
        print(name, round(len(t_)/1024), "KB", end="; ")
    print("total", round(tot/1024), "KB")
n2 = lambda v: ("%.2f" % v).rstrip("0").rstrip(".")
if __name__ == "__main__": write(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE/"out")
