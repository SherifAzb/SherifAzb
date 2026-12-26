import re, os, textwrap
from xml.sax.saxutils import escape as esc

TYPE="'Courier New', Courier, monospace"
SERIF="Georgia, 'Times New Roman', serif"
SANS="'Segoe UI', Helvetica, Arial, sans-serif"
HAND="'Segoe Print', 'Bradley Hand', 'Comic Sans MS', cursive"
PAPER="#f7f1e1"; MANILA="#ecd69a"; NAVY="#1d3557"; INK="#22272e"; RED="#c0392b"; STICKY="#ffe27a"; CARPET="#34495e"

def icon(name, x, y, size, color):
    s=open(f"node_modules/simple-icons/icons/{name}.svg").read()
    d=re.search(r'<path d="([^"]+)"',s).group(1)
    return f'<g transform="translate({x},{y}) scale({size/24})"><path d="{d}" fill="{color}"/></g>'

def powerbi(x,y,s):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><rect x="2" y="9" width="5" height="13" rx="1.5" fill="#F2C811"/><rect x="9.5" y="4" width="5" height="18" rx="1.5" fill="#E8A800"/><rect x="17" y="0" width="5" height="22" rx="1.5" fill="#C98A00"/></g>'
def excel(x,y,s):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><rect x="1" y="2" width="22" height="20" rx="3" fill="#217346"/><path d="M7 7l10 10M17 7L7 17" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></g>'
def pquery(x,y,s):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><rect x="1" y="2" width="22" height="20" rx="3" fill="#2e9e5b"/><path d="M1 9h22M1 15.5h22M9 9v13" stroke="#fff" stroke-width="1.6"/></g>'
def fx(x,y,s):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><rect x="1" y="2" width="22" height="20" rx="4" fill="#1d3557"/><text x="12" y="16.5" font-family="{SERIF}" font-style="italic" font-weight="bold" font-size="12" fill="#fff" text-anchor="middle">fx</text></g>'
def person(x,y,s,c):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><circle cx="12" cy="7" r="5" fill="{c}"/><path d="M2 23c0-6 4.5-9 10-9s10 3 10 9z" fill="{c}"/></g>'
def bank(x,y,s,c):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><path d="M12 1L1 8h22z" fill="{c}"/><rect x="3" y="10" width="3.5" height="9" fill="{c}"/><rect x="10.2" y="10" width="3.5" height="9" fill="{c}"/><rect x="17.5" y="10" width="3.5" height="9" fill="{c}"/><rect x="1" y="20" width="22" height="3" fill="{c}"/></g>'
def car(x,y,s,c):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><path d="M2 14l2.5-6.5A2 2 0 0 1 6.4 6h11.2a2 2 0 0 1 1.9 1.5L22 14v5h-3v-2H5v2H2z" fill="{c}"/><circle cx="7" cy="14" r="1.6" fill="#fff"/><circle cx="17" cy="14" r="1.6" fill="#fff"/></g>'
def cloud(x,y,s,c):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><path d="M6.5 19a5 5 0 0 1-.6-9.96A6.5 6.5 0 0 1 18.4 8.7 4.7 4.7 0 0 1 18 19z" fill="{c}"/></g>'
def phone_sig(x,y,s,c):
    k=s/24
    return f'<g transform="translate({x},{y}) scale({k})"><rect x="3" y="14" width="3.5" height="8" rx="1" fill="{c}"/><rect x="9" y="9" width="3.5" height="13" rx="1" fill="{c}"/><rect x="15" y="4" width="3.5" height="18" rx="1" fill="{c}"/><rect x="21" y="0" width="3" height="22" rx="1" fill="{c}"/></g>'

def save(name, w, h, body, defs=""):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{"<defs>"+defs+"</defs>" if defs else ""}{body}</svg>'
    open(f"assets/{name}.svg","w",encoding="utf-8").write(svg)

SHADOW='<filter id="sh" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity="0.28"/></filter>'
SHADOW_S='<filter id="sh2" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity="0.25"/></filter>'

# ---------- HEADER ----------
def header():
    W,H=1000,330
    defs=SHADOW+f'<pattern id="tile" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="{CARPET}"/><rect x="0" y="0" width="12" height="12" fill="#3a4c5f"/><rect x="12" y="12" width="12" height="12" fill="#3a4c5f"/></pattern>'
    b=f'<rect width="{W}" height="{H}" fill="url(#tile)"/>'
    # memo
    b+=f'<g transform="rotate(-1.2 340 170)" filter="url(#sh)"><rect x="40" y="26" width="640" height="282" rx="3" fill="{PAPER}"/>'
    b+=f'<rect x="40" y="26" width="640" height="46" fill="{NAVY}"/>'
    b+=f'<text x="62" y="55" font-family="{TYPE}" font-size="16" font-weight="bold" fill="#fff" letter-spacing="3">BENHA BRANCH</text>'
    b+=f'<text x="658" y="55" font-family="{TYPE}" font-size="12" fill="#c9d6e8" text-anchor="end" letter-spacing="2">DATA ANALYTICS DEPT. · INTEROFFICE MEMO</text>'
    b+=f'<text x="62" y="98" font-family="{TYPE}" font-size="12.5" fill="#555"><tspan font-weight="bold">TO:</tspan>   Whoever is hiring a data analyst intern</text>'
    b+=f'<text x="62" y="118" font-family="{TYPE}" font-size="12.5" fill="#555"><tspan font-weight="bold">RE:</tspan>   Two minutes of reading. Worth it, I think.</text>'
    b+=f'<line x1="62" y1="130" x2="658" y2="130" stroke="#b9ae92" stroke-dasharray="3 4"/>'
    b+=f'<text x="60" y="198" font-family="{SERIF}" font-size="74" font-weight="bold" fill="{NAVY}">Sherif Ayman</text>'
    b+=f'<text x="62" y="232" font-family="{TYPE}" font-size="15" fill="{INK}">Junior Data Analyst  ·  Power BI  ·  DAX  ·  Python</text>'
    b+=f'<text x="62" y="256" font-family="{TYPE}" font-size="13" fill="#666">3rd year, CS &amp; AI, Benha University · GPA 3.7 · Cairo</text>'
    b+=f'<rect x="62" y="272" width="160" height="5" fill="{RED}"/><rect x="226" y="272" width="60" height="5" fill="#e0a526"/><rect x="290" y="272" width="30" height="5" fill="{NAVY}"/>'
    b+='</g>'
    # paper clip
    b+=f'<path d="M628 14v44a8 8 0 0 0 16 0V18a5 5 0 0 0-10 0v36" fill="none" stroke="#9aa5b1" stroke-width="3" stroke-linecap="round" transform="rotate(8 636 40)"/>'
    # sticky
    b+=f'<g transform="rotate(4 810 100)" filter="url(#sh)"><rect x="700" y="28" width="236" height="188" fill="{STICKY}"/><rect x="700" y="28" width="236" height="22" fill="#f4cf4a"/>'
    for i,t in enumerate(["Check the row count","before AND after","the join.","","(Learned this one","the hard way.)"]):
        b+=f'<text x="718" y="{82+i*23}" font-family="{HAND}" font-size="17" fill="#3b3320">{esc(t)}</text>'
    b+='</g>'
    # stamp
    b+=f'<g transform="rotate(-11 775 255)"><rect x="690" y="216" width="170" height="78" rx="6" fill="none" stroke="{RED}" stroke-width="4"/><rect x="696" y="222" width="158" height="66" rx="3" fill="none" stroke="{RED}" stroke-width="1.5"/>'
    b+=f'<text x="775" y="248" font-family="{SANS}" font-size="14" font-weight="900" fill="{RED}" text-anchor="middle" letter-spacing="2">OPEN TO</text><text x="775" y="274" font-family="{SANS}" font-size="20" font-weight="900" fill="{RED}" text-anchor="middle" letter-spacing="1">INTERNSHIPS</text></g>'
    # mug
    b+=f'<g filter="url(#sh2)"><rect x="880" y="222" width="70" height="72" rx="8" fill="#fff"/><path d="M950 238h12a12 12 0 0 1 0 28h-12" fill="none" stroke="#fff" stroke-width="7"/><rect x="880" y="222" width="70" height="14" rx="6" fill="#5b3a29"/>'
    b+=f'<text x="915" y="258" font-family="{SANS}" font-size="9" font-weight="bold" fill="{NAVY}" text-anchor="middle">WORLD\'S</text><text x="915" y="270" font-family="{SANS}" font-size="9" font-weight="bold" fill="{NAVY}" text-anchor="middle">OKAYEST</text><text x="915" y="282" font-family="{SANS}" font-size="9" font-weight="bold" fill="{RED}" text-anchor="middle">ANALYST</text></g>'
    save("header",W,H,b,defs)

# ---------- KPI strip ----------
def kpis():
    items=[("3.7","GPA out of 4.00",NAVY),("130+","hours of data training","#2e7d4f"),("1st","Data Analysis Challenge",RED),("10","case files below","#b8860b")]
    W,H=1000,120; b=""; defs=SHADOW_S
    for i,(n,l,c) in enumerate(items):
        x=i*250+8
        b+=f'<g filter="url(#sh2)"><rect x="{x}" y="8" width="234" height="96" rx="6" fill="{PAPER}"/><rect x="{x}" y="8" width="8" height="96" rx="3" fill="{c}"/></g>'
        b+=f'<text x="{x+28}" y="68" font-family="{SERIF}" font-size="52" font-weight="bold" fill="{c}">{n}</text>'
        b+=f'<text x="{x+28}" y="92" font-family="{TYPE}" font-size="12" fill="#555">{esc(l)}</text>'
    save("kpis",W,H,b,defs)

# ---------- SECTION BANNERS ----------
def banner(name,title,sub,form,color):
    W,H=1000,70
    b=f'<rect width="{W}" height="{H}" fill="{PAPER}" rx="4"/><rect width="14" height="{H}" fill="{color}" rx="2"/>'
    b+=f'<text x="40" y="34" font-family="{TYPE}" font-size="11" fill="#888" letter-spacing="3">{esc(form)}</text>'
    b+=f'<text x="40" y="58" font-family="{SERIF}" font-size="28" font-weight="bold" fill="{NAVY}">{esc(title)}</text>'
    b+=f'<text x="{W-24}" y="58" font-family="{HAND}" font-size="15" fill="{color}" text-anchor="end">{esc(sub)}</text>'
    b+=f'<rect x="0" y="{H-3}" width="{W}" height="3" fill="{color}" opacity=".85"/><rect x="0" y="{H-7}" width="{W}" height="1" fill="{color}" opacity=".5"/>'
    save(name,W,H,b)

# ---------- STACK ----------
def stack():
    chips=[("Power BI",lambda x,y:powerbi(x,y,24)),("DAX",lambda x,y:fx(x,y,24)),("Power Query",lambda x,y:pquery(x,y,24)),("Excel + VBA",lambda x,y:excel(x,y,24)),
           ("Python",lambda x,y:icon("python",x,y,24,"#3776AB")),("pandas",lambda x,y:icon("pandas",x,y,24,"#150458")),("NumPy",lambda x,y:icon("numpy",x,y,24,"#4D77CF")),
           ("SQL",lambda x,y:icon("mysql",x,y,24,"#4479A1")),("C++",lambda x,y:icon("cplusplus",x,y,24,"#00599C")),("Git",lambda x,y:icon("git",x,y,24,"#F05032")),("GitHub",lambda x,y:icon("github",x,y,24,"#181717")),("Gemini API",lambda x,y:icon("googlegemini",x,y,24,"#8E75B2"))]
    W=1000; b=""; x=0; y=8; rowh=54; defs=SHADOW_S
    for label,ic in chips:
        w=int(58+len(label)*8.2)
        if x+w>W-4: x=0; y+=rowh
        b+=f'<g filter="url(#sh2)"><rect x="{x+4}" y="{y}" width="{w}" height="42" rx="21" fill="#fff" stroke="#d8ccb0"/></g>'
        b+=ic(x+20,y+9)
        b+=f'<text x="{x+52}" y="{y+26}" font-family="{SANS}" font-size="14" font-weight="600" fill="{INK}">{esc(label)}</text>'
        x+=w+12
    save("stack",W,y+rowh,b,defs)

# ---------- CASE CARDS ----------
cards=[
 ("001","83.1%","of revenue comes from Champions, 42.6% of customers","RFM Customer Segmentation",["Python","pandas","Segmentation"],"#150458",lambda x,y:icon("pandas",x,y,30,"#150458")),
 ("002","3x","churn risk when support tickets stay open over 8 hours","Vodafone Qatar: Churn",["Power BI","DAX","Star schema"],"#e60000",lambda x,y:icon("vodafone",x,y,30,"#e60000")),
 ("003","$176.95M","revenue tracked, FY 2023 to 2024. Margin 27.4%","Samsung: Executive Dashboard",["Power BI","DAX","Supply chain"],"#1428A0",lambda x,y:icon("samsung",x,y,30,"#1428A0")),
 ("004","16.12%","attrition rate across 1,470 employees","HR Attrition: Workforce Risk",["Power BI","DAX","Star schema"],"#7b3fa0",lambda x,y:person(x,y,30,"#7b3fa0")),
 ("005","99%","of customers who left had filed a complaint. 20.4% churned","Banque Misr: Financial Patterns",["EDA","Power BI","Excel"],"#8a5a00",lambda x,y:bank(x,y,30,"#8a5a00")),
 ("006","$2.87M","revenue left with churners, 18% of total. 26.6% churn","Telecom Churn & Revenue at Risk",["Power BI","DAX","Risk modeling"],"#c0392b",lambda x,y:phone_sig(x,y,30,"#c0392b")),
 ("007","EGP 204.7M","net revenue across 4 branches. Fact table empty in repo","Automotive BI: Multi-Branch",["Excel","Power Query","Dashboard"],"#217346",lambda x,y:car(x,y,30,"#217346")),
 ("008","$3.31M","of MRR (26.3%) sits in high-risk accounts","B2B SaaS: Customer Risk",["Python","Power BI","Risk scoring"],"#3776AB",lambda x,y:cloud(x,y,30,"#3776AB")),
 ("009","150,000","Uber rides in Delhi, 2025. Plus World Cup 2026 and teen mental health","Portfolio Series",["Power BI","Time-series","Geo-mapping"],"#0f7b6c",lambda x,y:icon("uber",x,y,30,"#111")),
 ("010","2 clients","Dubai and Saudi Arabia. 8-sheet system, 40+ owner statements","Freelance: Real Client Work",["Excel","VBA","Financial reporting"],"#b8860b",lambda x,y:excel(x,y,30)),
]
def card(i,c):
    num,metric,label,title,tags,col,ic=c
    W,H=490,210; defs=SHADOW_S
    b=f'<g filter="url(#sh2)"><path d="M6 30a6 6 0 0 1 6-6h120a6 6 0 0 1 5 3l9 12h326a6 6 0 0 1 6 6v155a6 6 0 0 1-6 6H12a6 6 0 0 1-6-6z" fill="{MANILA}"/></g>'
    b+=f'<text x="22" y="40" font-family="{TYPE}" font-size="12" font-weight="bold" fill="#6b5a2b" letter-spacing="2">CASE {num}</text>'
    b+=f'<rect x="14" y="54" width="462" height="146" rx="4" fill="{PAPER}"/><rect x="14" y="54" width="6" height="146" fill="{col}"/>'
    b+=f'<text x="34" y="80" font-family="{SANS}" font-size="14" font-weight="700" fill="{NAVY}">{esc(title)}</text>'
    b+=ic(432,62)
    fs=46 if len(metric)<8 else 38
    b+=f'<text x="34" y="128" font-family="{SERIF}" font-size="{fs}" font-weight="bold" fill="{col}">{esc(metric)}</text>'
    for j,l in enumerate(textwrap.wrap(label,50)[:2]):
        b+=f'<text x="34" y="{150+j*16}" font-family="{TYPE}" font-size="12" fill="#444">{esc(l)}</text>'
    x=34
    for t in tags:
        w=int(len(t)*6.9+18)
        b+=f'<rect x="{x}" y="176" width="{w}" height="18" rx="9" fill="{col}" opacity=".13"/><text x="{x+w/2}" y="189" font-family="{SANS}" font-size="10.5" font-weight="700" fill="{col}" text-anchor="middle">{esc(t)}</text>'
        x+=w+8
    save(f"case-{num}",W,H,b,defs)

# ---------- INCIDENT WALL ----------
def wall():
    W,H=1000,440
    defs=SHADOW_S+'<pattern id="cork" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#c79e66"/><circle cx="2" cy="2" r="1" fill="#b48850"/><circle cx="6" cy="6" r="1.2" fill="#d6ae78"/></pattern>'
    b=f'<rect width="{W}" height="{H}" rx="8" fill="url(#cork)"/><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="7" fill="none" stroke="#6b4a26" stroke-width="6"/>'
    notes=[("World Cup 2026","Players add up to 205 goals. Match scores add up to 216. Check which one you quote.",STICKY,-3),
           ("Image processing","13 filters. Best one beat the blurred plate by 0.04 dB. None restored edge energy (3271 to 1092). Nothing worked.","#ffb3c1",2),
           ("free-rooms-bfcai","16 rooms, 12 slots of 45 min a day, all hardcoded. Wrong next semester.","#a8e0ff",-2),
           ("Robot arm","Accepts a move only after the board has been still for 5 seconds.","#b9f5b0",3),
           ("Automotive BI","Fact table is empty in the committed file. Nothing refreshes from the repo.","#ffd59a",-2)]
    pos=[(40,36),(370,28),(700,40),(180,236),(550,232)]
    for (t,txt,col,rot),(x,y) in zip(notes,pos):
        w,h=260,168
        b+=f'<g transform="rotate({rot} {x+w/2} {y+h/2})" filter="url(#sh2)"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
        b+=f'<circle cx="{x+w/2}" cy="{y+12}" r="7" fill="{RED}"/><circle cx="{x+w/2-2}" cy="{y+10}" r="2" fill="#fff" opacity=".6"/>'
        b+=f'<text x="{x+16}" y="{y+46}" font-family="{HAND}" font-size="17" font-weight="bold" fill="#2b2b2b">{esc(t)}</text>'
        for j,l in enumerate(textwrap.wrap(txt,27)[:5]):
            b+=f'<text x="{x+16}" y="{y+72+j*21}" font-family="{HAND}" font-size="14.5" fill="#333">{esc(l)}</text>'
        b+='</g>'
    save("incidents",W,H,b,defs)

# ---------- PLAQUES ----------
def plaques():
    W,H=1000,230; defs=SHADOW
    items=[("1ST","DATA ANALYSIS CHALLENGE","Instant Software Solutions · 2026","#d4a017"),
           ("DONE","AI & DATA SCIENCE TRACK","DEPI with IBM · 15 December 2026","#8fb8de"),
           ("5TH","GDG BOOTCAMP & COMPETITION","Delivered under deadline · 2024","#c98f5a")]
    b=""
    for i,(big,t,s,c) in enumerate(items):
        x=i*334+4
        b+=f'<g filter="url(#sh)"><rect x="{x+6}" y="10" width="314" height="196" rx="8" fill="#2a1f17"/></g><rect x="{x+14}" y="18" width="298" height="180" rx="5" fill="#3a2b20" stroke="{c}" stroke-width="2.5"/><rect x="{x+22}" y="26" width="282" height="164" rx="3" fill="none" stroke="{c}" stroke-width="1" opacity=".6"/>'
        b+=f'<text x="{x+163}" y="104" font-family="{SERIF}" font-size="58" font-weight="bold" fill="{c}" text-anchor="middle">{big}</text>'
        b+=f'<line x1="{x+60}" y1="122" x2="{x+266}" y2="122" stroke="{c}" opacity=".6"/>'
        b+=f'<text x="{x+163}" y="148" font-family="{SANS}" font-size="12.5" font-weight="800" fill="#f3e9d2" text-anchor="middle" letter-spacing="1">{esc(t)}</text>'
        b+=f'<text x="{x+163}" y="170" font-family="{TYPE}" font-size="11.5" fill="#cdbf9f" text-anchor="middle">{esc(s)}</text>'
    save("plaques",W,H,b,defs)

# ---------- DESK (currently) ----------
def desk():
    W,H=1000,300; defs=SHADOW_S
    cols=[("LEARNING","#2e7d4f",["Window functions and CTEs in SQL","Machine learning fundamentals","Regression and clustering"]),
          ("BUILDING","#1d3557",["Portfolio v2 (the Marvel theme is retired)","More end-to-end case studies","Power BI templates other people can reuse"]),
          ("ASK ME ABOUT","#c0392b",["A 5-DOF robot arm (6 servos, PCA9685) that plays minimax and loses on purpose: 45% worse moves on easy, 20% medium, 0 hard","DAX other people can read","Turning a messy Excel into a story"])]
    b=""
    for i,(t,c,ls) in enumerate(cols):
        x=i*334+4
        b+=f'<g filter="url(#sh2)"><rect x="{x}" y="8" width="320" height="282" rx="6" fill="{PAPER}"/></g><rect x="{x}" y="8" width="320" height="40" rx="6" fill="{c}"/><rect x="{x}" y="30" width="320" height="18" fill="{c}"/>'
        b+=f'<text x="{x+18}" y="35" font-family="{TYPE}" font-size="14" font-weight="bold" fill="#fff" letter-spacing="3">{t}</text>'
        y=76
        for l in ls:
            lines=textwrap.wrap(l,35)
            b+=f'<circle cx="{x+22}" cy="{y-4}" r="3.5" fill="{c}"/>'
            for k,ln in enumerate(lines):
                b+=f'<text x="{x+36}" y="{y+k*18}" font-family="{SANS}" font-size="13.5" fill="{INK}">{esc(ln)}</text>'
            y+=len(lines)*18+14
    save("desk",W,H,b,defs)

# ---------- POLICY POSTER ----------
def policy():
    W,H=1000,250; defs=SHADOW
    rules=["Check the row count before and after every join.","One chart, one sentence. No sentence, no chart.","Name the thing that will break before someone else finds it.","A dashboard is done when someone who didn't build it can use it."]
    b=f'<g filter="url(#sh)"><rect x="60" y="10" width="880" height="226" fill="#fff"/></g><rect x="60" y="10" width="880" height="48" fill="{RED}"/>'
    b+=f'<text x="500" y="43" font-family="{SANS}" font-size="22" font-weight="900" fill="#fff" text-anchor="middle" letter-spacing="6">OFFICE POLICY</text>'
    for i,r in enumerate(rules):
        y=94+i*36
        b+=f'<circle cx="104" cy="{y-5}" r="13" fill="{NAVY}"/><text x="104" y="{y}" font-family="{SERIF}" font-size="15" font-weight="bold" fill="#fff" text-anchor="middle">{i+1}</text>'
        b+=f'<text x="132" y="{y}" font-family="{SANS}" font-size="17" fill="{INK}">{esc(r)}</text>'
    b+=f'<circle cx="80" cy="22" r="5" fill="#888"/><circle cx="920" cy="22" r="5" fill="#888"/>'
    save("policy",W,H,b,defs)

# ---------- CONTACT CHIPS ----------
def chip(name,label,bg,fg,ic):
    W,H=200,50
    b=f'<rect width="{W}" height="{H}" rx="25" fill="{bg}"/>'+ic+f'<text x="62" y="31" font-family="{SANS}" font-size="15" font-weight="700" fill="{fg}">{esc(label)}</text>'
    save(name,W,H,b)

def footer():
    W,H=1000,90
    b=f'<rect width="{W}" height="{H}" rx="6" fill="{NAVY}"/><text x="30" y="38" font-family="{TYPE}" font-size="13" fill="#9fb3cf" letter-spacing="3">END OF MEMO</text>'
    b+=f'<text x="30" y="66" font-family="{HAND}" font-size="18" fill="#fff">cc: your hiring manager. This memo will not self-destruct.</text>'
    b+=f'<text x="{W-30}" y="66" font-family="{SANS}" font-size="18" fill="#ffe27a" text-anchor="end">مجهود، وشوية DAX زيادة</text>'
    save("footer",W,H,b)

header(); kpis(); stack(); wall(); plaques(); desk(); policy(); footer()
banner("h-cases","Quarterly Reports","ten case files, one folder each","FORM 27-B  ·  PROJECTS",NAVY)
banner("h-incidents","Incident Reports","filed by me, against me","FORM 13-X  ·  THINGS THAT WENT WRONG",RED)
banner("h-review","Performance Review","the good paperwork","FORM 11-A  ·  ACHIEVEMENTS","#b8860b")
banner("h-desk","Currently at my desk","this quarter","FORM 02-C  ·  STATUS","#2e7d4f")
banner("h-policy","House Rules","posted next to the printer","FORM 00-P  ·  POLICY","#7b3fa0")
banner("h-contact","Reply to this memo","I answer within a day","FORM 99-R  ·  CONTACT",NAVY)
banner("h-stack","Desk supplies","tools I actually open daily","FORM 05-S  ·  STACK","#217346")
for i,c in enumerate(cards): card(i,c)
chip("c-email","Email","#D14836","#fff",icon("gmail",20,13,24,"#fff"))
chip("c-linkedin","LinkedIn","#0A66C2","#fff",'<rect x="20" y="13" width="24" height="24" rx="4" fill="#fff"/><text x="32" y="32" font-family="Arial" font-size="15" font-weight="bold" fill="#0A66C2" text-anchor="middle">in</text>')
chip("c-github","GitHub","#181717","#fff",icon("github",20,13,24,"#fff"))
chip("c-whatsapp","WhatsApp","#25D366","#073b1a",icon("whatsapp",20,13,24,"#073b1a"))
chip("c-portfolio","Portfolio","#e0a526","#2a1f17",'<circle cx="32" cy="25" r="11" fill="none" stroke="#2a1f17" stroke-width="2.4"/><ellipse cx="32" cy="25" rx="4.5" ry="11" fill="none" stroke="#2a1f17" stroke-width="2"/><path d="M21 25h22" stroke="#2a1f17" stroke-width="2"/>')
print(len(os.listdir("assets")),"assets")
