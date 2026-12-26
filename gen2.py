exec(open('gen.py').read().split("header(); kpis()")[0])

RM='@media (prefers-reduced-motion: reduce){*{animation:none !important}.j1{opacity:1 !important}.q0{opacity:1 !important}.fp{display:none}}'
def style(css): return f'<style>{css}{RM}</style>'
FB='transform-box:fill-box;'

# ---------------- HEADER (animated) ----------------
def header():
    W,H=1000,330
    css=(
     "@keyframes cyc3{0%{opacity:0}4%{opacity:1}29%{opacity:1}33%{opacity:0}100%{opacity:0}}"
     ".j{opacity:0;animation:cyc3 12s infinite}.j2{animation-delay:4s}.j3{animation-delay:8s}"
     "@keyframes slam{0%,2%{transform:scale(3.2);opacity:0}6%{transform:scale(.9);opacity:1}8%,88%{transform:scale(1);opacity:1}95%,100%{transform:scale(1);opacity:0}}"
     f".stamp{{{FB}transform-origin:center;animation:slam 10s infinite}}"
     "@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(2deg)}}"
     f".sticky{{{FB}transform-origin:50% 0;animation:sway 5s ease-in-out infinite}}"
     "@keyframes rise{0%{transform:translateY(10px);opacity:0}30%{opacity:.8}100%{transform:translateY(-18px);opacity:0}}"
     f".st{{{FB}animation:rise 2.6s infinite}}.st2{{animation-delay:.9s}}.st3{{animation-delay:1.7s}}"
     "@keyframes fall{0%{transform:translate(0,-40px) rotate(0);opacity:0}10%{opacity:.5}90%{opacity:.5}100%{transform:translate(50px,380px) rotate(260deg);opacity:0}}"
     f".fp{{{FB}transform-origin:center;animation:fall 9s linear infinite}}"
     "@keyframes blink{0%,60%{opacity:1}61%,100%{opacity:.15}}.cur{animation:blink 1s infinite}")
    defs=SHADOW+f'<pattern id="tile" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="{CARPET}"/><rect x="0" y="0" width="12" height="12" fill="#3a4c5f"/><rect x="12" y="12" width="12" height="12" fill="#3a4c5f"/><animateTransform attributeName="patternTransform" type="translate" from="0 0" to="24 24" dur="4s" repeatCount="indefinite"/></pattern>'+style(css)
    b=f'<rect width="{W}" height="{H}" fill="url(#tile)"/>'
    # falling papers (behind memo)
    for i,(x,d,dl) in enumerate([(30,9,0),(300,11,3),(560,10,6),(690,12,1.5),(900,9.5,4.5),(960,13,7)]):
        b+=f'<rect class="fp" x="{x}" y="0" width="22" height="28" rx="2" fill="#f7f1e1" style="animation-duration:{d}s;animation-delay:{dl}s"/>'
    # memo
    b+=f'<g transform="rotate(-1.2 340 170)" filter="url(#sh)"><rect x="40" y="26" width="640" height="282" rx="3" fill="{PAPER}"/>'
    b+=f'<rect x="40" y="26" width="640" height="46" fill="{NAVY}"/>'
    b+=f'<text x="62" y="55" font-family="{TYPE}" font-size="16" font-weight="bold" fill="#fff" letter-spacing="3">BENHA BRANCH</text>'
    b+=f'<text x="658" y="55" font-family="{TYPE}" font-size="12" fill="#c9d6e8" text-anchor="end" letter-spacing="2">DATA ANALYTICS DEPT.</text>'
    b+=f'<text x="62" y="98" font-family="{TYPE}" font-size="12.5" fill="#555"><tspan font-weight="bold">TO:</tspan>   Whoever is hiring a data analyst intern</text>'
    b+=f'<text x="62" y="118" font-family="{TYPE}" font-size="12.5" fill="#555"><tspan font-weight="bold">RE:</tspan>   Two minutes of reading. Worth it, I think.<tspan class="cur" font-weight="bold">_</tspan></text>'
    b+=f'<line x1="62" y1="130" x2="658" y2="130" stroke="#b9ae92" stroke-dasharray="3 4"/>'
    b+=f'<text x="60" y="198" font-family="{SERIF}" font-size="74" font-weight="bold" fill="{NAVY}">Sherif Ayman</text>'
    for cls,t in [("j j1","Junior Data Analyst  ·  Power BI  ·  DAX  ·  Python"),("j j2","Assistant (to the) Regional Dashboard"),("j j3","Regional Manager of Row Counts")]:
        b+=f'<text class="{cls}" x="62" y="232" font-family="{TYPE}" font-size="15" fill="{INK}">{esc(t)}</text>'
    b+=f'<text x="62" y="256" font-family="{TYPE}" font-size="13" fill="#666">3rd year, CS &amp; AI, Benha University · GPA 3.7 · Cairo</text>'
    b+=f'<rect x="62" y="272" width="160" height="5" fill="{RED}"/><rect x="226" y="272" width="60" height="5" fill="#e0a526"/><rect x="290" y="272" width="30" height="5" fill="{NAVY}"/>'
    b+='</g>'
    b+=f'<path d="M628 14v44a8 8 0 0 0 16 0V18a5 5 0 0 0-10 0v36" fill="none" stroke="#9aa5b1" stroke-width="3" stroke-linecap="round" transform="rotate(8 636 40)"/>'
    # sticky
    b+=f'<g transform="rotate(4 810 100)" filter="url(#sh)"><g class="sticky"><rect x="700" y="28" width="236" height="188" fill="{STICKY}"/><rect x="700" y="28" width="236" height="22" fill="#f4cf4a"/>'
    for i,t in enumerate(["Check the row count","before AND after","the join.","","(Learned this one","the hard way.)"]):
        b+=f'<text x="718" y="{82+i*23}" font-family="{HAND}" font-size="17" fill="#3b3320">{esc(t)}</text>'
    b+='</g></g>'
    # stamp
    b+=f'<g transform="rotate(-11 775 255)"><g class="stamp"><rect x="690" y="226" width="170" height="78" rx="6" fill="none" stroke="{RED}" stroke-width="4"/><rect x="696" y="232" width="158" height="66" rx="3" fill="none" stroke="{RED}" stroke-width="1.5"/>'
    b+=f'<text x="775" y="258" font-family="{SANS}" font-size="14" font-weight="900" fill="{RED}" text-anchor="middle" letter-spacing="2">OPEN TO</text><text x="775" y="284" font-family="{SANS}" font-size="20" font-weight="900" fill="{RED}" text-anchor="middle" letter-spacing="1">INTERNSHIPS</text></g></g>'
    # mug + steam
    for k,x in enumerate([898,915,932]):
        b+=f'<path class="st{"" if k==0 else k+1}" d="M{x} 218c-6-6 6-10 0-16" fill="none" stroke="#dfe7f1" stroke-width="3" stroke-linecap="round"/>'
    b+=f'<g filter="url(#sh2)"><rect x="880" y="222" width="70" height="72" rx="8" fill="#fff"/><path d="M950 238h12a12 12 0 0 1 0 28h-12" fill="none" stroke="#fff" stroke-width="7"/><rect x="880" y="222" width="70" height="14" rx="6" fill="#5b3a29"/>'
    b+=f'<text x="915" y="258" font-family="{SANS}" font-size="9" font-weight="bold" fill="{NAVY}" text-anchor="middle">WORLD\'S</text><text x="915" y="270" font-family="{SANS}" font-size="9" font-weight="bold" fill="{NAVY}" text-anchor="middle">OKAYEST</text><text x="915" y="282" font-family="{SANS}" font-size="9" font-weight="bold" fill="{RED}" text-anchor="middle">ANALYST</text></g>'
    # paper plane (SMIL)
    b+=f'<g><polygon points="0,0 -30,-9 -22,0 -30,9" fill="#fff" stroke="#9aa5b1" stroke-width="1.5"/><polygon points="0,0 -22,0 -30,9" fill="#dfe7f1"/><animateMotion path="M-60,310 C250,340 560,300 1060,12" dur="11s" repeatCount="indefinite" rotate="auto"/></g>'
    save("header",W,H,b,defs)

# ---------------- QUOTES (talking-head style, rotating) ----------------
quotes=[
 ("Would I rather be feared or loved? Easy. Both.","Michael Scott","Regional Manager","Would I rather have a fast dashboard or an accurate one? Both."),
 ("Bears. Beets. Battlestar Galactica.","Jim Halpert","Sales Representative","Pivot tables. Power Query. Pandas."),
 ("You miss 100% of the shots you don't take.","Michael Scott","Regional Manager","Also true of the rows you never checked."),
 ("Congratulations, universe. You win.","Jim Halpert","Sales Representative","Me, 3 hours into reconciling two totals."),
 ("I'm not superstitious, but I am a little stitious.","Michael Scott","Regional Manager","Same with nulls. I don't believe in them. I check anyway."),
 ("This is literally how they built the pyramids.","Jim Halpert","Sales Representative","A fair description of every Excel file I have inherited."),
]
def quotesvg():
    W,H=1000,210; N=len(quotes); P=6; T=N*P
    css=(f"@keyframes q{{0%{{opacity:0;transform:translateY(10px)}}2.5%{{opacity:1;transform:translateY(0)}}{100/N-2:.2f}%{{opacity:1}}{100/N:.2f}%{{opacity:0}}100%{{opacity:0}}}}"
         f".q{{opacity:0;animation:q {T}s infinite}}"
         f"@keyframes prog{{0%{{transform:scaleX(0)}}100%{{transform:scaleX(1)}}}}.pg{{{FB}transform-origin:left;animation:prog {P}s linear infinite}}"
         "@keyframes rec{0%,55%{opacity:1}56%,100%{opacity:.2}}.rec{animation:rec 1.4s infinite}")
    defs=f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2d3f55"/><stop offset="1" stop-color="#17212e"/></linearGradient>'+style(css)
    b=f'<rect width="{W}" height="{H}" rx="8" fill="url(#bg)"/>'
    b+=f'<text x="30" y="150" font-family="{SERIF}" font-size="120" fill="#e0a526" opacity=".35">“</text>'
    b+=f'<circle class="rec" cx="934" cy="28" r="6" fill="#e5322d"/><text x="948" y="33" font-family="{TYPE}" font-size="12" fill="#c9d6e8" letter-spacing="2">REC</text>'
    b+=f'<text x="34" y="30" font-family="{TYPE}" font-size="11" fill="#7f93ad" letter-spacing="3">TALKING HEAD · DUNDER BENHA</text>'
    for i,(q,who,role,tr) in enumerate(quotes):
        g=f'<g class="q{" q0" if i==0 else ""}" style="animation-delay:{i*P}s">'
        qs=textwrap.wrap(q,46)
        for j,l in enumerate(qs):
            g+=f'<text x="92" y="{84+j*36}" font-family="{SERIF}" font-size="30" font-style="italic" fill="#fff">{esc(l)}</text>'
        ytr=84+len(qs)*36+4
        g+=f'<text x="92" y="{ytr}" font-family="{TYPE}" font-size="14" fill="#ffe27a">In analytics: {esc(tr)}</text>'
        g+=f'<rect x="0" y="152" width="430" height="44" fill="{NAVY}"/><rect x="0" y="152" width="8" height="44" fill="#e0a526"/>'
        g+=f'<text x="26" y="172" font-family="{SANS}" font-size="16" font-weight="800" fill="#fff" letter-spacing="1">{who.upper()}</text><text x="26" y="188" font-family="{SANS}" font-size="12" fill="#a9bad1">{role}</text>'
        g+='</g>'
        b+=g
    b+=f'<rect class="pg" x="0" y="{H-5}" width="{W}" height="5" fill="#e0a526"/>'
    save("quotes",W,H,b,defs)

# ---------------- WALL (swaying notes) ----------------
def wall():
    W,H=1000,440
    css=("@keyframes nsway{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.6deg)}}"
         f".n{{{FB}transform-origin:50% 0;animation:nsway 4.5s ease-in-out infinite}}")
    defs=SHADOW_S+'<pattern id="cork" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#c79e66"/><circle cx="2" cy="2" r="1" fill="#b48850"/><circle cx="6" cy="6" r="1.2" fill="#d6ae78"/></pattern>'+style(css)
    b=f'<rect width="{W}" height="{H}" rx="8" fill="url(#cork)"/><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="7" fill="none" stroke="#6b4a26" stroke-width="6"/>'
    notes=[("World Cup 2026","Players add up to 205 goals. Match scores add up to 216. Check which one you quote.",STICKY,-3),
           ("Image processing","13 filters. Best one beat the blurred plate by 0.04 dB. None restored edge energy (3271 to 1092). Nothing worked.","#ffb3c1",2),
           ("free-rooms-bfcai","16 rooms, 12 slots of 45 min a day, all hardcoded. Wrong next semester.","#a8e0ff",-2),
           ("Robot arm","Accepts a move only after the board has been still for 5 seconds.","#b9f5b0",3),
           ("Automotive BI","Fact table is empty in the committed file. Nothing refreshes from the repo.","#ffd59a",-2)]
    pos=[(40,36),(370,28),(700,40),(180,236),(550,232)]
    for i,((t,txt,col,rot),(x,y)) in enumerate(zip(notes,pos)):
        w,h=260,168
        b+=f'<g transform="rotate({rot} {x+w/2} {y+h/2})" filter="url(#sh2)"><g class="n" style="animation-delay:-{i*0.9}s;animation-duration:{4+i*0.6}s"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
        b+=f'<circle cx="{x+w/2}" cy="{y+12}" r="7" fill="{RED}"/><circle cx="{x+w/2-2}" cy="{y+10}" r="2" fill="#fff" opacity=".6"/>'
        b+=f'<text x="{x+16}" y="{y+46}" font-family="{HAND}" font-size="17" font-weight="bold" fill="#2b2b2b">{esc(t)}</text>'
        for j,l in enumerate(textwrap.wrap(txt,27)[:5]):
            b+=f'<text x="{x+16}" y="{y+72+j*21}" font-family="{HAND}" font-size="14.5" fill="#333">{esc(l)}</text>'
        b+='</g></g>'
    save("incidents",W,H,b,defs)

# ---------------- PLAQUES (gold glint) ----------------
def plaques():
    W,H=1000,230
    css="@keyframes glint{0%{transform:translateX(-140px)}45%,100%{transform:translateX(420px)}}.gl{animation:glint 4.5s ease-in-out infinite}"
    defs=SHADOW+style(css)
    items=[("1ST","DATA ANALYSIS CHALLENGE","Instant Software Solutions · 2026","#d4a017"),
           ("DONE","AI & DATA SCIENCE TRACK","DEPI with IBM · 15 December 2026","#8fb8de"),
           ("5TH","GDG BOOTCAMP & COMPETITION","Delivered under deadline · 2024","#c98f5a")]
    b=""
    for i,(big,t,s,c) in enumerate(items):
        x=i*334+4
        defs+=f'<clipPath id="cp{i}"><rect x="{x+14}" y="18" width="298" height="180" rx="5"/></clipPath>'
        b+=f'<g filter="url(#sh)"><rect x="{x+6}" y="10" width="314" height="196" rx="8" fill="#2a1f17"/></g><rect x="{x+14}" y="18" width="298" height="180" rx="5" fill="#3a2b20" stroke="{c}" stroke-width="2.5"/><rect x="{x+22}" y="26" width="282" height="164" rx="3" fill="none" stroke="{c}" stroke-width="1" opacity=".6"/>'
        b+=f'<text x="{x+163}" y="104" font-family="{SERIF}" font-size="58" font-weight="bold" fill="{c}" text-anchor="middle">{big}</text>'
        b+=f'<line x1="{x+60}" y1="122" x2="{x+266}" y2="122" stroke="{c}" opacity=".6"/>'
        b+=f'<text x="{x+163}" y="148" font-family="{SANS}" font-size="12.5" font-weight="800" fill="#f3e9d2" text-anchor="middle" letter-spacing="1">{esc(t)}</text>'
        b+=f'<text x="{x+163}" y="170" font-family="{TYPE}" font-size="11.5" fill="#cdbf9f" text-anchor="middle">{esc(s)}</text>'
        b+=f'<g clip-path="url(#cp{i})"><g class="gl" style="animation-delay:{i*1.3}s"><polygon points="{x+30},18 {x+70},18 {x+40},198 {x},198" fill="#fff" opacity=".16"/></g></g>'
    save("plaques",W,H,b,defs)

# ---------------- FOOTER (stapler in jello) ----------------
def footer():
    W,H=1000,90
    css=f"@keyframes jig{{0%,100%{{transform:scale(1,1)}}20%{{transform:scale(1.05,.95)}}40%{{transform:scale(.96,1.04)}}60%{{transform:scale(1.03,.97)}}80%{{transform:scale(.99,1.01)}}}}.jl{{{FB}transform-origin:50% 100%;animation:jig 3s ease-in-out infinite}}"
    defs=style(css)
    b=f'<rect width="{W}" height="{H}" rx="6" fill="{NAVY}"/><text x="30" y="38" font-family="{TYPE}" font-size="13" fill="#9fb3cf" letter-spacing="3">END OF MEMO</text>'
    b+=f'<text x="30" y="66" font-family="{HAND}" font-size="18" fill="#fff">cc: your hiring manager. This memo will not self-destruct.</text>'
    b+=f'<text x="760" y="66" font-family="{SANS}" font-size="18" fill="#ffe27a" text-anchor="end">مجهود، وشوية DAX زيادة</text>'
    b+=f'<g class="jl"><rect x="800" y="22" width="150" height="56" rx="12" fill="#5de26b" opacity=".85" stroke="#2fb544" stroke-width="2"/><rect x="826" y="46" width="98" height="12" rx="3" fill="#c0392b"/><rect x="826" y="38" width="76" height="9" rx="3" fill="#8f2a20"/><rect x="826" y="58" width="98" height="5" rx="2" fill="#2b2b2b"/></g>'
    b+=f'<text x="875" y="16" font-family="{TYPE}" font-size="10" fill="#9fb3cf" text-anchor="middle">one stapler, as requested</text>'
    save("footer",W,H,b,defs)

header(); kpis(); stack(); wall(); plaques(); desk(); policy(); footer(); quotesvg()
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
