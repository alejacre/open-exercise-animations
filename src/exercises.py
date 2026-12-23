from rig import *
HIP=H["root"].z
def base(z,y,pit,ch=None,head=None):
    return dict(root=V((0,y,z)),pelvis=rx(pit),chest=rx(pit if ch is None else ch),head=rx((pit if ch is None else ch)*.35 if head is None else head))
SH=(H["upperarm01.L"]+H["upperarm01.R"])/2
def squat():
    B=barbell(2);tr=V((0,.105,1.435))
    def f(s):
        P=base(lerp(HIP-.012,.50,s),0,lerp(4,38,s),lerp(4,42,s),lerp(0,12,s))
        P["root"].y=.01-rig_pt(P,tr).y;b=rig_pt(P,tr);B.location=b
        for q,g in(("L",1),("R",-1)):
            P["leg"+q]=leg(q,.21,.03,yaw=20,pole=V((g*.5,-1,0)))
            P["arm"+q]=hand(q,b+V((g*.40,0,0)),(0,.15,1),(g*.3,.5,-1),shrug=0)
        return P
    return f,["quads","glutes"],["hams"],((2.7,-3.4,1.35),(0,0,.90),42)
def bench_press():
    B=barbell(2);bench(.27,1.25)
    for g in(-1,1):
        box((g*.56,.80,.55),(.06,.06,1.1),STEEL);box((g*.56,.74,1.0),(.05,.10,.03),STEEL);box((g*.56,.72,.02),(.07,.5,.04),STEEL)
    box((0,.80,.25),(1.12,.05,.05),STEEL)
    def f(s):
        P=base(.565,-.13,-90,-92,-90);sh=rig_pt(P,SH);P["protract"]=0
        b=V((0,lerp(sh.y-.02,sh.y-.13,s),lerp(sh.z+.555,.80,s)));B.location=b
        for q,g in(("L",1),("R",-1)):
            P["leg"+q]=leg(q,.27,-.50,yaw=15,pole=V((g*.25,-.4,1)))
            P["arm"+q]=hand(q,b+V((g*.40,0,0)),(0,.12,1),(g*1,-.45,-.5))
        return P
    return f,["chest"],["tri","delts"],((1.75,-3.0,2.25),(0,.05,.56),40)
def row():
    D=dumbbell();bench(-.05,1.25,x=.13)
    def f(s):
        P=base(.80,.30,78,84,60);P["chest"]=Matrix.Rotation(math.radians(lerp(3,-7,s)),3,'Y')@P["chest"]
        sh=rig_pt(P,H["upperarm01.R"]);sl=rig_pt(P,H["upperarm01.L"])
        g=V((lerp(sh.x-.02,-.20,s),lerp(sh.y,sh.y+.27,s),lerp(sh.z-.57,sh.z-.17,s)));D.location=g
        P["armR"]=hand("R",g,(0,lerp(0,-.12,s),-1),(-.25,1,.55),k=(0,1,0))
        P["armL"]=hand("L",(.17,sl.y-.02,.452),(.0,-1,0),(.6,.8,0),k=(1,0,0),wrist=False,depth=.012,grip=.5,curl=.12)
        P["legR"]=leg("R",.24,.38,yaw=12)
        P["legL"]=leg("L",.13,.66,z=.50,pole=V((0,-1,-.6)),kneel=True,shinfront=V((0,0,-1)));P["legL"]["foot"]=rx(82)
        return P
    return f,["lats"],["bi","delts"],((-3.1,-1.9,1.35),(0,-.05,.62),46)
def plank():
    def f(s):
        dz=.008*s;P=base(.262+dz,.0,81,83,70)
        sh=rig_pt(P,H["upperarm01.L"])
        for q,g in(("L",1),("R",-1)):
            P["leg"+q]=leg(q,.13,.835,z=.135,pole=V((0,-.2,-1)),yaw=0);P["leg"+q]["foot"]=rx(62);P["leg"+q]["toe"]=rx(20)
            P["arm"+q]=hand(q,(g*.17,sh.y-.25,.048),(-g*.12,-1,0),(0,.25,-1),k=(0,0,-1),wrist=True,curl=1)
        return P
    return f,["abs"],["delts"],((2.9,-1.9,.95),(0,.12,.22),50)
def rdl():
    B=barbell(2)
    def f(s):
        P=base(lerp(HIP-.01,HIP-.075,s),0,lerp(3,66,s),lerp(3,72,s),lerp(0,48,s))
        P["root"].y=-.095-rig_pt(P,SH).y+lerp(.03,.0,s);sh=rig_pt(P,SH)
        by=lerp(-.135,-.12,s);b=V((0,by,sh.z-.565));B.location=b
        for q,g in(("L",1),("R",-1)):
            P["leg"+q]=leg(q,.15,.03,yaw=8,pole=V((g*.15,-1,0)))
            P["arm"+q]=hand(q,b+V((g*.27,0,0)),(0,0,-1),(g*.5,.6,0))
        return P
    return f,["hams","glutes"],["lowback"],((3.4,1.9,1.25),(0,0,.86),39)
def ohp():
    B=barbell(1)
    def f(s):
        P=base(HIP-.008,0,0,lerp(2,-4,s),lerp(0,-6,s));sh=rig_pt(P,SH);P["shrug"]=lerp(16,0,s)
        b=V((0,lerp(-.0,-.165,ss(.15,.8,s)),lerp(sh.z+.60,sh.z+.045,s)));B.location=b
        for q,g in(("L",1),("R",-1)):
            P["leg"+q]=leg(q,.17,.0,yaw=12)
            P["arm"+q]=hand(q,b+V((g*.31,0,0)),(0,.18,1),(g*.55,-.35,-1))
        return P
    return f,["delts"],["tri"],((2.4,-3.7,1.4),(0,0,1.05),35)
def pullup():
    zb=2.28;cyl((-.75,0,zb),(.75,0,zb),.016,STEEL)
    for g in(-1,1):box((g*.75,0,zb/2+.02),(.07,.07,zb+.04),STEEL);box((g*.75,0,.02),(.07,.9,.04),STEEL)
    def f(s):
        P=base(0,0,0,lerp(-2,-14,s),lerp(-4,-14,s));P["pelvis"]=rx(lerp(2,-2,s));P["shrug"]=lerp(24,0,s)
        P["root"]=V((0,lerp(.03,.15,s),0));sh=rig_pt(P,SH)
        P["root"].z=lerp(zb-.575,zb-.13,s)-sh.z
        r=P["root"]
        for q,g in(("L",1),("R",-1)):
            P["leg"+q]=leg(q,.10,r.y+.20,z=r.z-.80,yaw=4);P["leg"+q]["foot"]=rx(48)
            P["arm"+q]=hand(q,(g*.34,0,zb),(0,-.08,1),(g*.8,-.15,-1))
        return P
    return f,["lats"],["bi"],((2.3,3.9,1.6),(0,0,1.22),33)
def lunge():
    DL,DR=dumbbell(),dumbbell()
    def f(s):
        st=ss(0,.62,s);dn=ss(.35,1,s)
        P=base(lerp(HIP-.008,.565,dn),lerp(0,-.36,st),lerp(1,4,s),lerp(1,8,s),2)
        P["legR"]=leg("R",.13,lerp(.0,-.74,st),z=FOOT+.11*math.sin(math.pi*st),yaw=5,pitch=-14*math.sin(math.pi*st))
        up=ss(.1,1,s);P["legL"]=leg("L",.13,lerp(0,.025,up),z=FOOT+lerp(0,.105,up),yaw=3,pole=V((.05,-1,-.25*up)));P["legL"]["foot"]=rx(lerp(0,55,up));P["legL"]["toe"]=rx(lerp(0,6,up))
        for q,g,d in(("L",1,DL),("R",-1,DR)):
            sh=rig_pt(P,H["upperarm01."+q]);a=V((g*.29,sh.y+.02,sh.z-.562));d.location=a
            P["arm"+q]=hand(q,a,(0,0,-1),(g*.4,1,0),k=(0,1,0))
        return P
    return f,["quads","glutes"],["hams"],((-3.4,-2.0,1.2),(0,-.3,.86),39)
# ---------------------------------------------------------------- helpers
SIDES=(("L",1),("R",-1));L_ARM=.562
FRONT=((2.4,-3.7,1.4),(0,0,.95),41);SIDE=((3.7,-1.9,1.25),(0,0,.92),39);BACK=((2.3,3.8,1.45),(0,0,.98),37)
LOW=((3.0,-2.0,1.15),(0,.05,.30),44);LIE=((2.3,-2.7,2.1),(0,.05,.56),41)
def stand(P,x=.15,y=.0,yaw=10):
    for q,g in SIDES:P["leg"+q]=leg(q,x,y,yaw=yaw,pole=V((g*.15,-1,0)))
    return P
def sh_(P,q):return rig_pt(P,H["upperarm01."+q])
def lying(y=-.13,z=.565,feet=True):
    P=base(z,y,-90,-92,-90)
    if feet:
        for q,g in SIDES:P["leg"+q]=leg(q,.27,y-.37,yaw=15,pole=V((g*.25,-.4,1)))
    return P
def arc(q,g,P,fd,k,pole,e):
    """hand at the end of a forearm of direction fd that starts at elbow e"""
    return hand(q,V(e)+V(fd)*.325,fd,pole,k=k)
def curl_arm(P,q,g,b,kind,x=.03):
    b=math.radians(b);fd=V((0,-math.sin(b),-math.cos(b)));e=sh_(P,q)+V((g*x,.015,-.268))
    k={"sup":(-g,0,0),"neu":(0,math.cos(b),-math.sin(b))}[kind]
    return arc(q,g,P,fd,k,(g*.05,.8,-.8),e)
def two(axis=Y):return {"L":dumbbell(),"R":dumbbell()}
# ---------------------------------------------------------------- barbell
def deadlift():
    B=barbell(2);yb=-.165
    def mk(s,z):
        P=base(z,0,lerp(2,52,s),lerp(2,56,s),lerp(0,26,s));P["root"].y=lerp(-.135,yb,s)-rig_pt(P,SH).y+lerp(.02,-.03,s);return P
    zb=.2+L_ARM-rig_pt(mk(1,0),SH).z
    def f(s):
        P=stand(mk(s,lerp(HIP-.01,zb,s)),.15,.05,10);b=V((0,lerp(-.14,yb,s),rig_pt(P,SH).z-L_ARM-.002));B.location=b
        for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.29,0,0)),(0,0,-1),(g*.5,.6,0))
        return P
    return f,["glutes","hams"],["lowback","quads","traps"],((3.6,-1.9,1.2),(0,0,.84),39)
def bb_row():
    B=barbell(2)
    def f(s):
        P=base(HIP-.13,0,58,62,40);P["root"].y=-.06-rig_pt(P,SH).y;stand(P,.17,.05);sh=rig_pt(P,SH);be=rig_pt(P,V((0,-.17,1.1)))
        b=V((0,lerp(sh.y,be.y,s),lerp(sh.z-.55,be.z-.02,s)));B.location=b
        for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.31,0,0)),(0,lerp(0,-.1,s),-1),(g*.5,.9,.7))
        return P
    return f,["lats"],["bi","reardelt","traps"],((3.4,-2.3,1.3),(0,-.1,.74),42)
def good_morning():
    B=barbell(1);tr=V((0,.105,1.435))
    def f(s):
        P=base(HIP-lerp(.01,.05,s),0,lerp(3,68,s),lerp(3,72,s),lerp(0,42,s));P["root"].y=lerp(.0,-.16,s)-rig_pt(P,tr).y;b=rig_pt(P,tr);B.location=b;stand(P,.17,.03)
        up=P["chest"]@V((0,.15,1))
        for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.40,0,0)),up,P["chest"]@V((g*.3,.5,-1)))
        return P
    return f,["hams","glutes"],["lowback"],((3.0,2.6,1.35),(0,0,.84),38)
def hip_thrust():
    B=barbell(2);bench_x(.52)
    def f(s):
        P=base(0,0,lerp(-90,-50,s),lerp(-86,-54,s),lerp(-62,-36,s));pin(P,V((0,.10,1.30)),(0,.42,.455))
        r=P["root"]
        for q,g in SIDES:P["leg"+q]=leg(q,.18,-.43,yaw=14,pole=V((g*.2,-.5,1)))
        b=r+P["pelvis"]@V((0,-.155,-.0));B.location=b
        for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.33,0,0)),(0,-1,-.35),(g*1,.3,.0))
        return P
    return f,["glutes"],["hams"],((3.2,-2.5,1.35),(0,.0,.42),43)
def bb_curl():
    B=barbell(1)
    def f(s):
        P=stand(base(HIP-.008,0,0,-2,0));b=None
        for q,g in SIDES:
            A=curl_arm(P,q,g,lerp(12,132,s),"sup",.045);P["arm"+q]=A;b=A["at"]
        B.location=V((0,b.y,b.z));return P
    return f,["bi"],["fore"],FRONT
def upright_row():
    B=barbell(1)
    def f(s):
        P=stand(base(HIP-.008,0,0,-1,0));P["shrug"]=lerp(0,10,s);sh=rig_pt(P,SH);b=V((0,lerp(-.15,-.19,s),lerp(sh.z-.545,sh.z-.10,s)));B.location=b
        for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.19,0,0)),(0,-.1,-1),(g*1,.1,.55))
        return P
    return f,["delts","traps"],["bi"],FRONT
def skullcrusher():
    B=barbell(1);bench(.27,1.25)
    def f(s):
        P=lying();c=math.radians(lerp(2,108,s));fd=V((0,math.sin(c),math.cos(c)))
        for q,g in SIDES:
            e=sh_(P,q)+V((g*-.01,.03,.265));P["arm"+q]=arc(q,g,P,fd,(g,0,0),(0,-1,.45),e);b=P["arm"+q]["at"]
        B.location=V((0,b.y,b.z));return P
    return f,["tri"],[],((2.9,-1.9,1.7),(0,.15,.62),42)
def overhead_ext():
    B=barbell(1)
    def f(s):
        P=stand(base(HIP-.008,0,0,-3,-2));P["shrug"]=16;c=math.radians(lerp(3,118,s));fd=V((0,math.sin(c),math.cos(c)))
        for q,g in SIDES:
            e=sh_(P,q)+V((g*-.0,-.045,.26));P["arm"+q]=arc(q,g,P,fd,(g,0,0),(0,-1,.5),e);b=P["arm"+q]["at"]
        B.location=V((0,b.y,b.z));return P
    return f,["tri"],[],((3.3,-2.6,1.45),(0,0,1.10),34)
def close_bench():
    B=barbell(1);bench(.27,1.25)
    def f(s):
        P=lying();sh=rig_pt(P,SH);b=V((0,lerp(sh.y-.02,sh.y-.17,s),lerp(sh.z+.57,.80,s)));B.location=b
        for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.19,0,0)),(0,.12,1),(g*.35,-1,-.4))
        return P
    return f,["tri"],["chest","delts"],((1.75,-3.0,2.25),(0,.05,.56),40)
# ---------------------------------------------------------------- dumbbells
def db_bench():
    D=two();bench(.27,1.25)
    def f(s):
        P=lying()
        for q,g in SIDES:
            sh=sh_(P,q);a=V((lerp(g*.20,g*.41,s),sh.y-lerp(.02,.10,s),lerp(sh.z+.56,.76,s)));put(D[q],a,X);P["arm"+q]=hand(q,a,(0,.08,1),(g*1,-.5,-.5))
        return P
    return f,["chest"],["tri","delts"],((1.75,-3.0,2.25),(0,.05,.56),40)
def db_fly():
    D=two();bench(.27,1.25)
    def f(s):
        P=lying();a=math.radians(lerp(3,84,s))
        for q,g in SIDES:
            d=V((g*math.sin(a),-.08,math.cos(a)));w=sh_(P,q)+d*lerp(.55,.53,s);put(D[q],w,Y)
            P["arm"+q]=hand(q,w,(g*math.sin(a*.75),0,math.cos(a*.75)),(g*.3,-.5,-1),k=(0,-1,0))
        return P
    return f,["chest"],["delts"],((1.75,-3.0,2.25),(0,.05,.56),40)
def incline_press():
    D=two();incline_bench(-.02,40)
    def f(s):
        P=base(.565,-.13,-50,-50,-46)
        for q,g in SIDES:P["leg"+q]=leg(q,.25,-.55,yaw=15,pole=V((g*.25,-.6,1)))
        for q,g in SIDES:
            sh=sh_(P,q);a=V((lerp(g*.18,g*.36,s),sh.y+lerp(-.10,-.17,s),sh.z+lerp(.55,.09,s)));put(D[q],a,X);P["arm"+q]=hand(q,a,(0,-.05,1),(g*1,-.1,-.8))
        return P
    return f,["chest"],["delts","tri"],((2.5,-2.9,1.6),(0,-.02,.80),39)
def db_press():
    D=two()
    def f(s):
        P=stand(base(HIP-.008,0,0,-2,0));P["shrug"]=lerp(16,0,s)
        for q,g in SIDES:
            sh=sh_(P,q);a=V((lerp(g*.17,g*.33,s),lerp(0,-.05,s),sh.z+lerp(.58,.10,s)));put(D[q],a,X);P["arm"+q]=hand(q,a,(0,.05,1),(g*1,-.2,-.9))
        return P
    return f,["delts"],["tri"],((2.4,-3.7,1.4),(0,0,1.05),35)
def lateral_raise():
    D=two()
    def f(s):
        P=stand(base(HIP-.008,0,1,3,0));a=math.radians(lerp(9,86,s))
        for q,g in SIDES:
            d=V((g*math.sin(a),-.14,-math.cos(a))).normalized();w=sh_(P,q)+d*.55;put(D[q],w,Y);P["arm"+q]=hand(q,w,d,(0,1,-.2),k=(0,1,0))
        return P
    return f,["delts"],["traps"],FRONT
def front_raise():
    D=two()
    def f(s):
        P=stand(base(HIP-.008,0,0,lerp(1,-3,s),0));a=math.radians(lerp(12,90,s))
        for q,g in SIDES:
            d=V((0,-math.sin(a),-math.cos(a)));w=sh_(P,q)+d*.555;put(D[q],w,X);P["arm"+q]=hand(q,w,d,(g*1,.4,-.4))
        return P
    return f,["delts"],[],((3.0,-3.2,1.35),(0,-.1,1.0),37)
def rear_fly():
    D=two()
    def f(s):
        P=base(HIP-.10,0,62,66,44);P["root"].y=-.02-rig_pt(P,SH).y-.02;stand(P,.15,.05);a=math.radians(lerp(4,82,s))
        for q,g in SIDES:
            d=V((g*math.sin(a),-.05,-math.cos(a)));w=sh_(P,q)+d*.545;put(D[q],w,Y);P["arm"+q]=hand(q,w,d,(0,1,.4),k=(0,1,0))
        return P
    return f,["reardelt"],["traps","lats"],((2.2,-3.4,1.5),(0,-.1,.78),41)
def _dbcurl(kind,ax):
    def ex():
        D=two()
        def f(s):
            P=stand(base(HIP-.008,0,0,-2,0));b=lerp(10,134,s)
            for q,g in SIDES:
                A=curl_arm(P,q,g,b,kind,.055);P["arm"+q]=A;put(D[q],A["at"],A["k"])
            return P
        return f,["bi"],["fore"],FRONT
    return ex
db_curl=_dbcurl("sup",X);hammer_curl=_dbcurl("neu",Y)
def goblet_squat():
    D=dumbbell()
    def f(s):
        P=base(lerp(HIP-.012,.49,s),0,lerp(2,24,s),lerp(2,26,s),lerp(0,8,s));P["root"].y=lerp(.0,-.02,s)-rig_pt(P,V((0,.0,1.2))).y+lerp(0,.06,s)
        for q,g in SIDES:P["leg"+q]=leg(q,.21,.03,yaw=22,pole=V((g*.55,-1,0)))
        c=rig_pt(P,V((0,-.235,1.30)));put(D,c,Z)
        for q,g in SIDES:P["arm"+q]=hand(q,c+V((g*.028,0,.0)),(-g*.12,-.35,1),(g*.35,.1,-1),k=(0,-1,-.35),depth=.02,curl=.75)
        return P
    return f,["quads","glutes"],["hams"],((2.7,-3.4,1.35),(0,0,.86),40)
def sumo_squat():
    D=dumbbell()
    def f(s):
        P=base(lerp(HIP-.09,.52,s),.03,lerp(3,16,s),lerp(3,18,s),lerp(0,6,s))
        for q,g in SIDES:P["leg"+q]=leg(q,.42,.0,yaw=42,pole=V((g*1,-.9,0)))
        sh=rig_pt(P,SH);c=V((0,sh.y-.03,sh.z-.53));put(D,c,Z)
        for q,g in SIDES:P["arm"+q]=hand(q,c+V((g*.03,0,0)),(-g*.25,0,-1),(g*1,.25,0),k=(0,1,0),depth=.02,curl=.8)
        return P
    return f,["quads","glutes"],["hams"],((2.2,-3.7,1.3),(0,0,.84),40)
def db_rdl():
    D=two()
    def f(s):
        P=base(lerp(HIP-.01,HIP-.075,s),0,lerp(3,66,s),lerp(3,72,s),lerp(0,48,s));P["root"].y=-.095-rig_pt(P,SH).y+lerp(.03,0,s);stand(P,.14,.03,8)
        for q,g in SIDES:
            sh=sh_(P,q);a=V((g*.21,lerp(-.15,-.13,s),sh.z-.555));put(D[q],a,X);P["arm"+q]=hand(q,a,(0,0,-1),(g*.5,.6,0))
        return P
    return f,["hams","glutes"],["lowback"],((3.4,1.9,1.25),(0,0,.86),39)
def db_row2():
    D=two()
    def f(s):
        P=base(HIP-.13,0,58,62,40);P["root"].y=-.06-rig_pt(P,SH).y;stand(P,.17,.05)
        for q,g in SIDES:
            sh=sh_(P,q);a=V((g*lerp(.21,.25,s),lerp(sh.y,sh.y+.27,s),lerp(sh.z-.555,sh.z-.17,s)));put(D[q],a,Y);P["arm"+q]=hand(q,a,(0,lerp(0,-.12,s),-1),(g*.25,1,.6),k=(0,1,0))
        return P
    return f,["lats"],["bi","reardelt"],((3.4,-2.3,1.3),(0,-.1,.74),42)
def db_shrug():
    D=two()
    def f(s):
        P=stand(base(HIP-.008,0,0,1,0));P["shrug"]=lerp(-3,26,s)
        for q,g in SIDES:P["arm"+q]=None
        for q,g in SIDES:
            sg=g;c=P["chest"]@Matrix.Rotation(math.radians(-sg*P["shrug"]),3,'Y');sh=rig_pt(P,H["clavicle."+q])+c@(H["upperarm01."+q]-H["clavicle."+q])
            a=V((g*.27,.0,sh.z-.553));put(D[q],a,Y);P["arm"+q]=hand(q,a,(0,0,-1),(g*.4,1,0),k=(0,1,0))
        return P
    return f,["traps"],[],BACK
def calf_raise():
    D=two()
    def f(s):
        up=.085*s;P=base(HIP-.006+up,-.015*s,0,0,0)
        for q,g in SIDES:
            P["leg"+q]=leg(q,.12,.0+.03*s,z=FOOT+up,yaw=6,pole=V((0,-1,0)));P["leg"+q]["foot"]=rz(g*6)@rx(38*s);P["leg"+q]["toe"]=rz(g*6)@rx(4*s)
            sh=sh_(P,q);a=V((g*.28,.0,sh.z-L_ARM));put(D[q],a,Y);P["arm"+q]=hand(q,a,(0,0,-1),(g*.4,1,0),k=(0,1,0))
        return P
    return f,["calves"],[],BACK
def _dbhang(P,D):
    for q,g in SIDES:
        sh=sh_(P,q);a=V((g*.29,sh.y+.02,sh.z-L_ARM));put(D[q],a,Y);P["arm"+q]=hand(q,a,(0,0,-1),(g*.4,1,0),k=(0,1,0))
    return P
def reverse_lunge():
    D=two()
    def f(s):
        st=ss(0,.62,s);dn=ss(.3,1,s);P=base(lerp(HIP-.008,.565,dn),lerp(0,.36,st),lerp(1,5,s),lerp(1,9,s),2)
        P["legL"]=leg("L",.13,.0,yaw=5);P["legR"]=leg("R",.13,lerp(0,.765,st),z=FOOT+lerp(0,.105,st)+.06*math.sin(math.pi*st),yaw=3,pole=V((-.05,-1,-.25*st)))
        P["legR"]["foot"]=rx(lerp(0,55,st));P["legR"]["toe"]=rx(lerp(0,6,st));return _dbhang(P,D)
    return f,["quads","glutes"],["hams"],((3.4,-2.0,1.2),(0,.2,.88),41)
def bulgarian():
    D=two();bench_x(.80,.9,.42)
    def f(s):
        P=base(lerp(.86,.55,s),lerp(.06,.13,s),lerp(5,12,s),lerp(6,16,s),4)
        P["legL"]=leg("L",.12,-.23,yaw=5);P["legR"]=leg("R",.12,.70,z=.50,pole=V((0,-1,-1)));P["legR"]["foot"]=rx(98);P["legR"]["shinfront"]=V((0,-.4,-1));return _dbhang(P,D)
    return f,["quads","glutes"],["hams"],((3.6,-1.8,1.25),(0,.22,.84),40)
# ---------------------------------------------------------------- bodyweight
def air_squat():
    def f(s):
        P=base(lerp(HIP-.012,.47,s),0,lerp(2,34,s),lerp(2,38,s),lerp(0,8,s));P["root"].y=lerp(0,-.02,s)-rig_pt(P,V((0,0,1.2))).y+lerp(0,.02,s);a=math.radians(lerp(10,88,s))
        for q,g in SIDES:
            P["leg"+q]=leg(q,.20,.03,yaw=20,pole=V((g*.5,-1,0)));d=V((-g*.12*s,-math.sin(a),-math.cos(a)));P["arm"+q]=hand(q,sh_(P,q)+d*.55,d,(g*1,.4,-.4),curl=.15,depth=.0)
        return P
    return f,["quads","glutes"],["hams"],((3.0,-3.1,1.3),(0,-.05,.86),40)
AY,AZ,BL=.86,.135,None
def _prone(zs):
    """straight body from the toes to the shoulders at height zs"""
    BLn=(SH-(H["foot.L"]+H["foot.R"])/2).length*.992;ph=math.asin((zs-AZ)/BLn);pit=90-math.degrees(ph)
    P=base(0,0,pit,pit,pit-14);pin(P,SH,(0,AY-BLn*math.cos(ph),zs))
    for q,g in SIDES:
        P["leg"+q]=leg(q,.11,AY,z=AZ,pole=V((0,-.2,-1)),yaw=0);P["leg"+q]["foot"]=rx(62);P["leg"+q]["toe"]=rx(20)
    return P
def push_up():
    def f(s):
        P=_prone(lerp(.545,.215,s))
        for q,g in SIDES:P["arm"+q]=hand(q,(g*.27,-.47,.012),(-g*.08,-1,0),(g*.7,1,.3),grip=.55,depth=.012,curl=.08)
        return P
    return f,["chest"],["tri","delts"],((2.9,-2.2,1.15),(0,.12,.28),46)
def mountain_climber():
    def f(s):
        P=_prone(.545)
        for q,g in SIDES:P["arm"+q]=hand(q,(g*.21,-.43,.012),(-g*.05,-1,0),(g*.5,1,.2),grip=.55,depth=.012,curl=.08)
        P["legR"]=leg("R",.11,lerp(AY,.20,s),z=AZ+.06*math.sin(math.pi*s)+.05*s,pole=V((0,-1,-.5)),yaw=0);P["legR"]["foot"]=rx(62);P["legR"]["toe"]=rx(lerp(20,45,s));return P
    return f,["abs"],["quads","delts"],((-2.9,-2.0,1.05),(0,.12,.30),46)
def superman():
    def f(s):
        P=base(.115,.0,90,lerp(88,66,s),lerp(80,50,s));a=lerp(.0,.42,s)
        for q,g in SIDES:
            P["leg"+q]=leg(q,.13,.82,z=lerp(.085,.27,s),pole=V((0,-.1,-1)),yaw=0);P["leg"+q]["foot"]=rx(lerp(150,160,s))
            sh=sh_(P,q);d=V((g*.12,-1,a-.12)).normalized();P["arm"+q]=hand(q,sh+d*.55,d,(g*1,0,.3),curl=.12,depth=0)
        return P
    return f,["lowback","glutes"],["hams"],((3.0,-1.7,1.0),(0,-.05,.2),44)
def reach_crunch():
    def f(s):
        P=base(.105,.12,-90,lerp(-92,-60,s),lerp(-90,-48,s))
        for q,g in SIDES:
            P["leg"+q]=leg(q,.14,-.50,yaw=6,pole=V((0,-.3,1)));sh=sh_(P,q);d=V((0,-1,lerp(.12,.35,s))).normalized();P["arm"+q]=hand(q,sh+d*.55,d,(g*1,0,-.3),curl=.12,depth=0)
        return P
    return f,["abs"],[],((3.0,-1.7,1.1),(0,.05,.26),45)
def _sides(P,z=.02):
    for q,g in SIDES:
        sh=sh_(P,q);P["arm"+q]=hand(q,(g*.31,sh.y-.50,z),(0,-1,0),(g*1,0,.25),curl=.1,depth=.012)
    return P
def leg_raise():
    def f(s):
        a=math.radians(lerp(88,8,s));P=base(.115,.18,-90,-91,-90)
        for q,g in SIDES:
            h=P["root"]+P["pelvis"]@(H["upperleg01."+q]-H["root"]);d=V((0,-math.cos(a),math.sin(a)));P["leg"+q]=leg(q,.1,0,pole=V((0,math.sin(a),math.cos(a))))
            P["leg"+q]["ankle"]=h+d*.845;P["leg"+q]["foot"]=rx(-90-math.degrees(a)+28)
        return _sides(P)
    return f,["abs"],["quads"],((3.2,-1.7,1.25),(0,-.02,.42),41)
def glute_bridge():
    def f(s):
        P=base(0,0,lerp(-118,-92,s),lerp(-112,-92,s),lerp(-92,-90,s));pin(P,V((0,.10,1.34)),(0,.42,.03))
        for q,g in SIDES:P["leg"+q]=leg(q,.15,-.42,yaw=6,pole=V((0,-.3,1)))
        return _sides(P)
    return f,["glutes"],["hams"],((3.0,-1.8,1.05),(0,.0,.27),45)
def _bar():
    zb=2.28;cyl((-.75,0,zb),(.75,0,zb),.016,STEEL)
    for g in(-1,1):box((g*.75,0,zb/2+.02),(.07,.07,zb+.04),STEEL);box((g*.75,0,.02),(.07,.9,.04),STEEL)
    return zb
def chin_up():
    zb=_bar()
    def f(s):
        P=base(0,0,0,lerp(-2,-12,s),lerp(-4,-14,s));P["shrug"]=lerp(24,0,s);P["root"]=V((0,lerp(.03,.16,s),0));P["root"].z=lerp(zb-.60,zb-.13,s)-rig_pt(P,SH).z;r=P["root"]
        for q,g in SIDES:
            P["leg"+q]=leg(q,.10,r.y+.20,z=r.z-.80,yaw=4);P["leg"+q]["foot"]=rx(48);P["arm"+q]=hand(q,(g*.19,0,zb),(0,.0,1),(g*.25,-1,-.6),k=(-g,0,0))
        return P
    return f,["lats","bi"],[],((2.6,-3.7,1.6),(0,0,1.22),33)
def knee_raise():
    zb=_bar()
    def f(s):
        P=base(0,.03,lerp(0,-16,s),lerp(-1,-3,s),0);P["shrug"]=22;P["root"].z=0;P["root"].z=zb-.60-rig_pt(P,SH).z;a=math.radians(lerp(8,98,s))
        for q,g in SIDES:
            h=P["root"]+P["pelvis"]@(H["upperleg01."+q]-H["root"]);k=h+V((g*.01,-math.sin(a),-math.cos(a)))*.42;P["leg"+q]=leg(q,.1,0,pole=V((0,-1,.35)));b=math.radians(lerp(6,8,s))
            P["leg"+q]["ankle"]=k+V((0,math.sin(b),-math.cos(b)))*.425;P["leg"+q]["foot"]=rx(28);P["arm"+q]=hand(q,(g*.30,0,zb),(0,0,1),(g*.8,.2,-1))
        return P
    return f,["abs"],["quads"],((2.9,-3.5,1.6),(0,0,1.22),33)
def bench_dip():
    bench_x(.10,1.0)
    def f(s):
        P=base(0,0,lerp(-2,2,s),lerp(0,6,s),0);pin(P,SH,(0,lerp(-.09,-.13,s),lerp(.962,.70,s)))
        for q,g in SIDES:
            P["leg"+q]=leg(q,.13,-.79,z=.09,pole=V((0,-.2,1)));P["leg"+q]["foot"]=rx(-38)
            P["arm"+q]=hand(q,(g*.24,-.005,.452),(0,-1,-.12),(g*.12,1,.25),grip=.5,depth=.012,curl=.25)
        return P
    return f,["tri"],["chest","delts"],((3.5,-2.1,1.25),(0,-.3,.55),42)

# ---------------------------------------------------------------- variations
def pullup_wide():
    zb=_bar()
    def f(s):
        P=base(0,0,0,lerp(-2,-14,s),lerp(-4,-14,s));P["shrug"]=lerp(24,0,s);P["root"]=V((0,lerp(.03,.15,s),0));P["root"].z=lerp(zb-.475,zb-.12,s)-rig_pt(P,SH).z;r=P["root"]
        for q,g in SIDES:
            P["leg"+q]=leg(q,.10,r.y+.20,z=r.z-.80,yaw=4);P["leg"+q]["foot"]=rx(48);P["arm"+q]=hand(q,(g*.50,0,zb),(g*.1,-.08,1),(g*.8,-.1,-1))
        return P
    return f,["lats"],["bi","reardelt"],((2.3,3.9,1.6),(0,0,1.22),33)
def dead_hang():
    zb=_bar()
    def f(s):
        P=base(0,.03,0,-1,0);P["shrug"]=lerp(27,15,s);P["root"].z=zb-lerp(.60,.575,s)-rig_pt(P,SH).z;r=P["root"]
        for q,g in SIDES:
            P["leg"+q]=leg(q,.09,r.y+.03,z=r.z-.836,yaw=4);P["leg"+q]["foot"]=rx(40);P["arm"+q]=hand(q,(g*.27,0,zb),(0,0,1),(g*.8,.2,-1))
        return P
    return f,["fore"],["lats"],((2.9,-3.5,1.6),(0,0,1.22),33)
def hanging_leg_raise():
    zb=_bar()
    def f(s):
        P=base(0,.03,lerp(0,-20,s),lerp(-1,-4,s),0);P["shrug"]=22;P["root"].z=zb-.60-rig_pt(P,SH).z;a=math.radians(lerp(6,92,s))
        for q,g in SIDES:
            h=P["root"]+P["pelvis"]@(H["upperleg01."+q]-H["root"]);d=V((0,-math.sin(a),-math.cos(a)));P["leg"+q]=leg(q,.1,0,pole=V((0,-math.cos(a),math.sin(a))));P["leg"+q]["ankle"]=h+d*.842;P["leg"+q]["foot"]=rx(-math.degrees(a)+30);P["arm"+q]=hand(q,(g*.30,0,zb),(0,0,1),(g*.8,.2,-1))
        return P
    return f,["abs"],["quads"],((3.4,-2.9,1.6),(0,-.1,1.22),33)
def _push(w,prim,sec,inw):
    def ex():
        def f(s):
            P=_prone(lerp(.545 if w<.35 else .50,.215,s))
            for q,g in SIDES:P["arm"+q]=hand(q,(g*w,-.47+(.03 if w<.15 else 0),.012),(-g*inw,-1,0),(g*(.35 if w<.15 else 1),1,.3),grip=.55,depth=.012,curl=.08)
            return P
        return f,prim,sec,((2.9,-2.2,1.15),(0,.12,.28),46)
    return ex
diamond_push=_push(.075,["tri"],["chest","delts"],.75);wide_push=_push(.41,["chest"],["delts","tri"],0)
def sumo_deadlift():
    B=barbell(2);yb=-.10
    def mk(s,z):
        P=base(z,0,lerp(2,42,s),lerp(2,45,s),lerp(0,20,s));P["root"].y=yb-rig_pt(P,SH).y+lerp(.0,-.02,s);return P
    zb=.2+L_ARM-rig_pt(mk(1,0),SH).z
    def f(s):
        P=mk(s,lerp(HIP-.075,zb,s));b=V((0,lerp(-.135,yb,s),rig_pt(P,SH).z-L_ARM-.002));B.location=b
        for q,g in SIDES:P["leg"+q]=leg(q,.40,.03,yaw=38,pole=V((g*1,-.9,0)));P["arm"+q]=hand(q,b+V((g*.17,0,0)),(0,0,-1),(g*.6,.6,0))
        return P
    return f,["glutes","quads"],["hams","adductors","lowback"],((2.6,-3.3,1.25),(0,0,.84),39)
def bb_calf():
    B=barbell(2);tr=V((0,.105,1.435))
    def f(s):
        up=.085*s;P=base(HIP-.006+up,-.015*s,1,2,0);b=rig_pt(P,tr);B.location=b
        for q,g in SIDES:
            P["leg"+q]=leg(q,.13,.03*s,z=FOOT+up,yaw=6,pole=V((0,-1,0)));P["leg"+q]["foot"]=rz(g*6)@rx(38*s);P["leg"+q]["toe"]=rz(g*6)@rx(4*s);P["arm"+q]=hand(q,b+V((g*.40,0,0)),(0,.15,1),(g*.3,.5,-1))
        return P
    return f,["calves"],[],((2.6,3.6,1.4),(0,0,.94),37)
def _split(bar):
    def ex():
        if bar:B=barbell(1);tr=V((0,.105,1.435))
        else:D=two()
        def f(s):
            P=base(lerp(.80,.565,s),0,lerp(2,5,s),lerp(3,8,s),2);P["legL"]=leg("L",.13,-.38,yaw=5);P["legR"]=leg("R",.13,.40,z=FOOT+.105,yaw=3,pole=V((-.05,-1,-.3)));P["legR"]["foot"]=rx(55);P["legR"]["toe"]=rx(6)
            if not bar:return _dbhang(P,D)
            b=rig_pt(P,tr);B.location=b
            for q,g in SIDES:P["arm"+q]=hand(q,b+V((g*.40,0,0)),(0,.15,1),(g*.3,.5,-1))
            return P
        return f,["quads","glutes"],["hams"],((3.5,-2.0,1.25),(0,.0,.86),40)
    return ex
bb_split=_split(True);db_split=_split(False)
def pullover():
    D=dumbbell();bench(.27,1.25)
    def f(s):
        P=lying();a=math.radians(lerp(-6,82,s));sh=rig_pt(P,SH);c=sh+V((0,math.sin(a),math.cos(a)))*.50;put(D,c,V((0,math.sin(a),math.cos(a))))
        for q,g in SIDES:P["arm"+q]=hand(q,c+V((g*.03,0,0)),(-g*.3,math.sin(a),math.cos(a)),(g*1,-.5,.2),k=(0,-math.cos(a),math.sin(a)),depth=.02,curl=.8)
        return P
    return f,["lats","chest"],["tri"],((2.9,-1.9,1.7),(0,.15,.62),40)
def single_leg_rdl():
    def f(s):
        t=lerp(3,82,s);P=base(HIP-lerp(.012,.035,s),lerp(0,.06,s),t,t+2,lerp(0,55,s));a=math.radians(lerp(6,84,s));P["legL"]=leg("L",.07,.03,yaw=4)
        h=P["root"]+P["pelvis"]@(H["upperleg01.R"]-H["root"]);P["legR"]=leg("R",.1,0,pole=V((0,-math.cos(a),-math.sin(a))));P["legR"]["ankle"]=h+V((0,math.sin(a),-math.cos(a)))*.835;P["legR"]["foot"]=rx(math.degrees(a)+8)
        for q,g in SIDES:P["arm"+q]=hand(q,sh_(P,q)+V((g*.06,0,-.55)),(0,0,-1),(g*1,.5,0),curl=.2,depth=0)
        return P
    return f,["hams","glutes"],["lowback"],((3.7,-1.5,1.25),(0,.05,.84),40)
def wall_sit():
    box((0,.215,1.0),(1.5,.06,2.0),mat("wall",(.62,.63,.63),.8),.005)
    def f(s):
        P=base(.50-.004*s,.055,0,-1,0)
        for q,g in SIDES:P["leg"+q]=leg(q,.14,-.39,yaw=6,pole=V((g*.05,-1,.6)));P["arm"+q]=hand(q,sh_(P,q)+V((g*.05,-.34,-.39)),(0,-.8,-.6),(g*.6,1,0),curl=.15,depth=0)
        return P
    return f,["quads"],["glutes"],((3.0,-2.9,1.35),(0,0,.74),41)
def bird_dog():
    def f(s):
        P=base(.50,.22,86,88,72);k=P["root"]
        P["legL"]=leg("L",.11,.70,z=.075,pole=V((0,-1,-.75)),kneel=True,shinfront=V((0,0,-1)));P["legL"]["foot"]=rx(150)
        a=lerp(0,1,s);P["legR"]=leg("R",.11,lerp(.70,1.055,s),z=lerp(.075,.51,s),pole=V((0,-1,-.75)),kneel=True,shinfront=V((0,-.0,-1)));P["legR"]["foot"]=rx(lerp(150,100,s))
        sr,sl=sh_(P,"R"),sh_(P,"L");P["armR"]=hand("R",(sr.x+.01,sr.y+.01,.012),(0,-1,0),(-.6,1,.1),grip=.55,depth=.012,curl=.08)
        d=V((0,-math.sin(math.radians(92*s)),-math.cos(math.radians(92*s))));P["armL"]=hand("L",sl+d*lerp(.50,.55,s),(0,-1,lerp(0,.05,s)),(.6,1,.1),grip=.55,depth=.012,curl=.08);
        return P
    return f,["lowback","glutes"],["abs","delts"],((3.1,-1.7,1.15),(0,.15,.36),43)
def incline_bb():
    B=barbell(1);incline_bench(-.02,40)
    def f(s):
        P=base(.565,-.13,-50,-50,-46);sh=rig_pt(P,SH);b=V((0,sh.y+lerp(-.10,-.19,s),sh.z+lerp(.55,.09,s)));B.location=b
        for q,g in SIDES:P["leg"+q]=leg(q,.25,-.55,yaw=15,pole=V((g*.25,-.6,1)));P["arm"+q]=hand(q,b+V((g*.38,0,0)),(0,-.05,1),(g*1,-.1,-.8))
        return P
    return f,["chest"],["delts","tri"],((2.5,-2.9,1.6),(0,-.02,.80),39)
def kettlebell():
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.095,location=(0,0,-.135));o=add(bpy.context.object,IRON)
    for p in o.data.polygons:p.use_smooth=True
    bpy.ops.mesh.primitive_torus_add(major_radius=.058,minor_radius=.0155,location=(0,0,-.045),rotation=(math.pi/2,0,0),major_segments=40);h=add(bpy.context.object,STEEL);h.scale=(1.15,1,1)
    for p in h.data.polygons:p.use_smooth=True
    return group([o,h])
def kb_swing():
    K=kettlebell()
    def f(s):
        P=base(lerp(HIP-.01,.76,s),0,lerp(0,52,s),lerp(-3,56,s),lerp(0,30,s));P["root"].y=lerp(0,.20,s)
        for q,g in SIDES:P["leg"+q]=leg(q,.23,.03,yaw=16,pole=V((g*.4,-1,0)))
        a=math.radians(lerp(88,-20,s));sh=rig_pt(P,SH);d=V((0,-math.sin(a),-math.cos(a)));c=sh+d*.535;K.location=c;K.rotation_euler=(-a,0,0)
        for q,g in SIDES:P["arm"+q]=hand(q,c+V((g*.03,0,0)),V((-g*.25,0,0))+d,(g*1,.3,-.3),curl=1)
        return P
    return f,["glutes","hams"],["lowback","delts"],((3.7,-2.0,1.2),(0,-.1,.88),39)
def lateral_lunge():
    def f(s):
        st=ss(0,.6,s);dn=ss(.25,1,s);P=base(lerp(HIP-.01,.60,dn),lerp(0,.13,dn),lerp(1,32,dn),lerp(1,36,dn),lerp(0,8,s));P["root"].x=lerp(0,-.40,st)
        P["legL"]=leg("L",.14,.0,yaw=6);P["legR"]=leg("R",lerp(.14,.62,st),0,z=FOOT+.07*math.sin(math.pi*st),yaw=14,pole=V((-.3,-1,0)));c=rig_pt(P,V((0,-.27,1.30)))
        for q,g in SIDES:P["arm"+q]=hand(q,c+V((g*.02,0,0)),(-g*.55,-.3,.6),(g*1,.2,-.8),k=(0,-1,-.3),curl=.35,depth=.015)
        return P
    return f,["quads","glutes"],["adductors"],((1.6,-4.0,1.3),(-.2,0,.86),39)
# ---------------------------------------------------------------- common mistakes (3D viewer only)
def _knees_in(P,s):
    for q,g in SIDES:
        L=P["leg"+q];L["pole"]=V((lerp(L["pole"].x,-g*.42,min(1,s*1.6)),-1,0))
def _heels_up(P,s):
    for q,g in SIDES:
        L=P["leg"+q];u=ss(.2,1,s);L["ankle"]=L["ankle"]+V((0,.02*u,.065*u));L["toe"]=L["foot"]@rx(4*u);L["foot"]=L["foot"]@rx(28*u)
def _round(P,s):
    a=SH;p=rig_pt(P,a);u=.25+.75*s;P["pelvis"]=rx(-20*u)@P["pelvis"];P["chest"]=rx(20*u)@P["chest"];P["head"]=rx(14*u)@P["head"];pin(P,a,p)
def _hips(d):
    def m(P,s):
        p=rig_pt(P,SH);u=.7+.3*s;P["pelvis"]=rx(d*u)@P["pelvis"];P["chest"]=rx(d*u*.7)@P["chest"];pin(P,SH,p)
    return m
def _flare(P,s):
    for q,g in SIDES:P["arm"+q]["pole"]=V((g*1,.45,-.15))
KI=("knees-in","Knees falling in","Rodillas hacia dentro",_knees_in);HU=("heels-up","Heels lifting","Talones levantados",_heels_up);RB=("rounded-back","Rounded back","Espalda redondeada",_round)
SAG=("hips-sag","Hips sagging","Cadera hundida",_hips(-9));HIGH=("hips-high","Hips too high","Cadera muy alta",_hips(15));FL=("elbows-flared","Elbows flared","Codos muy abiertos",_flare)
MISTAKES={"barbell-back-squat":[KI,HU],"bodyweight-squat":[KI,HU],"dumbbell-goblet-squat":[KI,HU],"dumbbell-sumo-squat":[KI],"barbell-romanian-deadlift":[RB],"dumbbell-romanian-deadlift":[RB],"barbell-deadlift":[RB,KI],"barbell-sumo-deadlift":[RB,KI],
"barbell-bent-over-row":[RB],"dumbbell-bent-over-row":[RB],"barbell-good-morning":[RB],"front-plank":[SAG,HIGH],"push-up":[SAG,HIGH],"wide-push-up":[SAG,HIGH],"diamond-push-up":[SAG,HIGH],"barbell-bench-press":[FL],"dumbbell-bench-press":[FL],"kettlebell-swing":[RB],"glute-bridge":[KI],"barbell-hip-thrust":[KI]}

# id: (function, name, Spanish name, equipment, level)
CATALOG={
"barbell-back-squat":(squat,"Barbell Back Squat","Sentadilla con barra",["barbell","rack"]),
"barbell-bench-press":(bench_press,"Barbell Bench Press","Press banca",["barbell","bench"]),
"barbell-romanian-deadlift":(rdl,"Barbell Romanian Deadlift","Peso muerto rumano",["barbell"]),
"barbell-overhead-press":(ohp,"Barbell Overhead Press","Press militar",["barbell"]),
"barbell-deadlift":(deadlift,"Barbell Deadlift","Peso muerto",["barbell"]),
"barbell-bent-over-row":(bb_row,"Barbell Bent-Over Row","Remo con barra",["barbell"]),
"barbell-good-morning":(good_morning,"Barbell Good Morning","Buenos días con barra",["barbell"]),
"barbell-hip-thrust":(hip_thrust,"Barbell Hip Thrust","Hip thrust con barra",["barbell","bench"]),
"barbell-curl":(bb_curl,"Barbell Curl","Curl con barra",["barbell"]),
"barbell-upright-row":(upright_row,"Barbell Upright Row","Remo al mentón",["barbell"]),
"barbell-skullcrusher":(skullcrusher,"Barbell Skullcrusher","Press francés tumbado",["barbell","bench"]),
"barbell-overhead-triceps-extension":(overhead_ext,"Barbell Overhead Triceps Extension","Extensión de tríceps sobre la cabeza",["barbell"]),
"barbell-close-grip-bench-press":(close_bench,"Close-Grip Bench Press","Press banca agarre cerrado",["barbell","bench"]),
"dumbbell-one-arm-row":(row,"One-Arm Dumbbell Row","Remo con mancuerna a una mano",["dumbbell","bench"]),
"dumbbell-forward-lunge":(lunge,"Dumbbell Forward Lunge","Zancada con mancuernas",["dumbbell"]),
"dumbbell-bench-press":(db_bench,"Dumbbell Bench Press","Press banca con mancuernas",["dumbbell","bench"]),
"dumbbell-fly":(db_fly,"Dumbbell Fly","Aperturas con mancuernas",["dumbbell","bench"]),
"dumbbell-incline-press":(incline_press,"Dumbbell Incline Press","Press inclinado con mancuernas",["dumbbell","incline bench"]),
"dumbbell-shoulder-press":(db_press,"Dumbbell Shoulder Press","Press de hombro con mancuernas",["dumbbell"]),
"dumbbell-lateral-raise":(lateral_raise,"Dumbbell Lateral Raise","Elevaciones laterales",["dumbbell"]),
"dumbbell-front-raise":(front_raise,"Dumbbell Front Raise","Elevaciones frontales",["dumbbell"]),
"dumbbell-rear-delt-fly":(rear_fly,"Dumbbell Rear Delt Fly","Pájaros con mancuernas",["dumbbell"]),
"dumbbell-curl":(db_curl,"Dumbbell Curl","Curl con mancuernas",["dumbbell"]),
"dumbbell-hammer-curl":(hammer_curl,"Dumbbell Hammer Curl","Curl martillo",["dumbbell"]),
"dumbbell-goblet-squat":(goblet_squat,"Dumbbell Goblet Squat","Sentadilla goblet",["dumbbell"]),
"dumbbell-sumo-squat":(sumo_squat,"Dumbbell Sumo Squat","Sentadilla sumo",["dumbbell"]),
"dumbbell-romanian-deadlift":(db_rdl,"Dumbbell Romanian Deadlift","Peso muerto rumano con mancuernas",["dumbbell"]),
"dumbbell-bent-over-row":(db_row2,"Dumbbell Bent-Over Row","Remo inclinado con mancuernas",["dumbbell"]),
"dumbbell-shrug":(db_shrug,"Dumbbell Shrug","Encogimientos con mancuernas",["dumbbell"]),
"dumbbell-calf-raise":(calf_raise,"Dumbbell Calf Raise","Elevación de talones",["dumbbell"]),
"dumbbell-reverse-lunge":(reverse_lunge,"Dumbbell Reverse Lunge","Zancada atrás con mancuernas",["dumbbell"]),
"dumbbell-bulgarian-split-squat":(bulgarian,"Bulgarian Split Squat","Sentadilla búlgara",["dumbbell","bench"]),
"front-plank":(plank,"Front Plank","Plancha",[]),
"pull-up":(pullup,"Pull-Up","Dominadas",["pull-up bar"]),
"chin-up":(chin_up,"Chin-Up","Dominadas supinas",["pull-up bar"]),
"hanging-knee-raise":(knee_raise,"Hanging Knee Raise","Elevación de rodillas colgado",["pull-up bar"]),
"bodyweight-squat":(air_squat,"Bodyweight Squat","Sentadilla sin peso",[]),
"push-up":(push_up,"Push-Up","Flexiones",[]),
"mountain-climber":(mountain_climber,"Mountain Climber","Escalador",[]),
"superman":(superman,"Superman","Superman",[]),
"reach-crunch":(reach_crunch,"Reach Crunch","Crunch con brazos estirados",[]),
"lying-leg-raise":(leg_raise,"Lying Leg Raise","Elevación de piernas tumbado",[]),
"glute-bridge":(glute_bridge,"Glute Bridge","Puente de glúteo",[]),
"bench-dip":(bench_dip,"Bench Dip","Fondos en banco",["bench"]),
"wide-grip-pull-up":(pullup_wide,"Wide-Grip Pull-Up","Dominadas agarre ancho",["pull-up bar"]),
"dead-hang":(dead_hang,"Dead Hang","Colgarse de la barra",["pull-up bar"]),
"hanging-leg-raise":(hanging_leg_raise,"Hanging Leg Raise","Elevación de piernas colgado",["pull-up bar"]),
"diamond-push-up":(diamond_push,"Diamond Push-Up","Flexiones diamante",[]),
"wide-push-up":(wide_push,"Wide Push-Up","Flexiones abiertas",[]),
"barbell-sumo-deadlift":(sumo_deadlift,"Barbell Sumo Deadlift","Peso muerto sumo",["barbell"]),
"barbell-calf-raise":(bb_calf,"Barbell Calf Raise","Elevación de talones con barra",["barbell","rack"]),
"barbell-split-squat":(bb_split,"Barbell Split Squat","Sentadilla dividida con barra",["barbell","rack"]),
"dumbbell-split-squat":(db_split,"Dumbbell Split Squat","Sentadilla dividida con mancuernas",["dumbbell"]),
"dumbbell-pullover":(pullover,"Dumbbell Pullover","Pullover con mancuerna",["dumbbell","bench"]),
"single-leg-romanian-deadlift":(single_leg_rdl,"Single-Leg Romanian Deadlift","Rumano a una pierna",[]),
"wall-sit":(wall_sit,"Wall Sit","Sentadilla en pared",[]),
"bird-dog":(bird_dog,"Bird Dog","Bird dog",[]),
"barbell-incline-bench-press":(incline_bb,"Barbell Incline Bench Press","Press inclinado con barra",["barbell","incline bench"]),
"kettlebell-swing":(kb_swing,"Kettlebell Swing","Swing con kettlebell",["kettlebell"]),
"lateral-lunge":(lateral_lunge,"Lateral Lunge","Zancada lateral",[]),
}
