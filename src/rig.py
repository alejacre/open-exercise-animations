import bpy,sys,os,math,numpy as np
from mathutils import Matrix,Vector,Quaternion
V=Vector
X=V((1,0,0));Y=V((0,1,0));Z=V((0,0,1))
rx=lambda d:Matrix.Rotation(math.radians(d),3,'X')
rz=lambda d:Matrix.Rotation(math.radians(d),3,'Z')
def lerp(a,b,t):return a+(b-a)*t
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)
def frame(a,b):
    a=a.normalized();b=(b-a*b.dot(a)).normalized();c=a.cross(b)
    return Matrix((a,b,c)).transposed()
def slerp(A,B,t):return A.to_quaternion().slerp(B.to_quaternion(),t).to_matrix()

bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","model","body.glb"))
arm=[o for o in bpy.data.objects if o.type=="ARMATURE"][0]
body=bpy.data.objects["base"]
for o in list(bpy.data.objects):
    if o not in (arm,body): bpy.data.objects.remove(o)
arm.animation_data_clear(); body.animation_data_clear()
R={b.name:b.matrix_local.to_3x3() for b in arm.data.bones}
H={b.name:b.head_local.copy() for b in arm.data.bones}
T={b.name:b.tail_local.copy() for b in arm.data.bones}
PAR={b.name:(b.parent.name if b.parent else None) for b in arm.data.bones}
ORDER=[b.name for b in arm.data.bones]   # parents come first
for p in arm.pose.bones: p.rotation_mode='QUATERNION'

# ---- hands: rest frame (h = wrist->knuckles, k = index->pinky, p = palm side)
HAND={}
for s in "LR":
    w=H["wrist."+s];h=(H["finger3-1."+s]-w);k=(H["finger5-1."+s]-H["finger2-1."+s])
    F=frame(h,k);p=F.col[2].copy()
    curl=T["finger3-3."+s]-H["finger3-1."+s]
    sg=1 if curl.dot(p)>0 else -1
    HAND[s]=dict(F=F,sg=sg,p=p*sg,len=h.length)

def solve2(a,c,l1,l2,pole):
    d=c-a;L=min(d.length,(l1+l2)*.9995);n=d.normalized()
    x=(l1*l1-l2*l2+L*L)/(2*L);y=math.sqrt(max(0,l1*l1-x*x))
    q=(pole-n*pole.dot(n)).normalized()
    return a+n*x+q*y,a+n*L

def pose(P):
    D={};pos={}
    def place(b,d):
        q=PAR[b];D[b]=d
        pos[b]=P["root"].copy() if q is None else pos[q]+D[q]@(H[b]-H[q])
    pel=P["pelvis"];ch=P["chest"];hd=P.get("head",ch)
    sp={"root":0,"pelvis.L":0,"pelvis.R":0,"spine05":.15,"spine04":.4,"spine03":.65,"spine02":.9,"spine01":1}
    for b in ORDER:
        q=PAR[b]
        if b in sp: place(b,slerp(pel,ch,sp[b]))
        elif b.startswith("neck"): place(b,slerp(ch,hd,{"1":.3,"2":.55,"3":.8}[b[5]]))
        elif b=="head": place(b,hd)
        elif b.startswith("clavicle"):
            s=b[-1];sg=1 if s=="L" else -1
            place(b,ch@Matrix.Rotation(math.radians(-sg*P.get("shrug",0)),3,'Y')@Matrix.Rotation(math.radians(-sg*P.get("protract",0)),3,'Z'))
        elif b.startswith("shoulder01"): place(b,D[q])
        elif b.startswith("upperleg01"):
            s=b[-1];place(b,Matrix.Identity(3));L=P["leg"+s]
            hip=pos[b];kn="lowerleg01."+s;an="foot."+s
            l1=(H[kn]-H[b]).length;l2=(H[an]-H[kn]).length
            k,a=solve2(hip,L["ankle"],l1,l2,L["pole"])
            L["err"]=(a-L["ankle"]).length
            f0=-Y
            nrm=(k-hip).cross(L["pole"])  # hinge axis
            D[b]=frame(k-hip,L["pole"])@frame(H[kn]-H[b],f0).transposed()
            fw=nrm.cross(a-k)
            if fw.dot(L["pole"])<0 and abs(fw.normalized().dot(L["pole"].normalized()))>.05 and not L.get("kneel"): fw=-fw
            if L.get("shinfront"): fw=L["shinfront"]
            L["Ds"]=frame(a-k,fw)@frame(H[an]-H[kn],f0).transposed()
        elif b.startswith("upperleg02"): place(b,D[q])
        elif b.startswith("lowerleg"): place(b,P["leg"+b[-1]]["Ds"])
        elif b.startswith("foot"): place(b,P["leg"+b[-1]]["foot"])
        elif b.startswith("toe"): place(b,P["leg"+b[-1]].get("toe",P["leg"+b[-1]]["foot"]))
        elif b.startswith("upperarm01"):
            s=b[-1];place(b,Matrix.Identity(3));A=P["arm"+s];hh=HAND[s]
            el="lowerarm01."+s;wr="wrist."+s
            # hand orientation from hand direction + knuckle axis
            N=frame(A["h"],A["k"]);Dh=N@hh["F"].transposed()
            off=hh["F"].col[0]*(hh["len"]*A.get("grip",.88))+hh["p"]*A.get("depth",.03)
            wp=A["at"]-Dh@off if not A.get("wrist") else A["at"]
            l1=(H[el]-H[b]).length;l2=(H[wr]-H[el]).length
            e,w=solve2(pos[b],wp,l1,l2,A["pole"])
            u0=H[el]-H[b];v0=H[wr]-H[el];n0=u0.cross(v0)
            n=(e-pos[b]).cross(w-e)
            if n.length<1e-4:n=(e-pos[b]).cross(-A["pole"])
            D[b]=frame(e-pos[b],n)@frame(u0,n0).transposed()
            A["Df"]=frame(w-e,n)@frame(v0,n0).transposed();A["Dh"]=Dh
            # forearm twist: half way to the hand, still aimed at the wrist
            m=slerp(A["Df"],Dh,.6);a0=v0.normalized();q2=(m@a0).rotation_difference((w-e).normalized())
            A["Dt"]=q2.to_matrix()@m;A["err"]=(w-wp).length
        elif b.startswith("upperarm02"): place(b,D[q])
        elif b.startswith("lowerarm01"): place(b,P["arm"+b[-1]]["Df"])
        elif b.startswith("lowerarm02"): place(b,P["arm"+b[-1]]["Dt"])
        elif b.startswith("wrist") or b.startswith("metacarpal"): place(b,P["arm"+b[-1]]["Dh"])
        elif b.startswith("finger"):
            s=b[-1];A=P["arm"+s];hh=HAND[s];j=int(b[8]);f=int(b[6])
            c=A.get("curl",1)
            ax=hh["F"].col[0].cross(hh["p"]).normalized()
            if f==1: ang=[10,30,40][j-1]*c;loc=Matrix.Rotation(math.radians(ang),3,ax)
            else: loc=Matrix.Rotation(math.radians([58,78,45][j-1]*c),3,ax)
            place(b,D[q]@loc)
        else: place(b,D[q])
    # to pose space
    M={}
    for b in ORDER:
        M[b]=Matrix.Translation(pos[b])@(D[b]@R[b]).to_4x4()
        q=PAR[b];rest=Matrix.Translation(H[b])@R[b].to_4x4()
        if q is None: basis=rest.inverted()@M[b]
        else:
            rq=Matrix.Translation(H[q])@R[q].to_4x4()
            basis=(rq.inverted()@rest).inverted()@(M[q].inverted()@M[b])
        pb=arm.pose.bones[b];pb.location=basis.to_translation();pb.rotation_quaternion=basis.to_quaternion()
    return D,pos

# world position of a point fixed to the chest, given root position
def rig_pt(P,rest,b="spine01"):
    pel,ch=P["pelvis"],P["chest"];w={"root":0,"spine05":.15,"spine04":.4,"spine03":.65,"spine02":.9,"spine01":1}
    ch_=["root","spine05","spine04","spine03","spine02","spine01"];p=P["root"].copy()
    for a,c in zip(ch_,ch_[1:]): p=p+slerp(pel,ch,w[a])@(H[c]-H[a])
    return p+ch@(rest-H[b])

# ---- look
def mat(n,c,r=.55,m=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*c,1);b.inputs["Roughness"].default_value=r;b.inputs["Metallic"].default_value=m;return x
IRON=mat("iron",(.17,.18,.19),.45,.2);STEEL=mat("steel",(.42,.44,.45),.3,.7);PAD=mat("pad",(.12,.125,.13),.6)
def add(o,m):
    o.data.materials.clear();o.data.materials.append(m);return o
def cyl(a,b,r,m,v=40,bev=0):
    a,b=V(a),V(b);bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=(b-a).length,location=(a+b)/2)
    o=bpy.context.object;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();add(o,m)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    if bev:
        k=o.modifiers.new("b","BEVEL");k.width=bev;k.segments=3
    return o
def box(c,d,m,bev=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False)
    k=o.modifiers.new("b","BEVEL");k.width=bev;k.segments=4;return add(o,m)
def group(os):
    e=bpy.data.objects.new("grp",None);S.collection.objects.link(e)
    for o in os:o.parent=e
    return e
def barbell(plates=1):
    o=[cyl((-1.02,0,0),(1.02,0,0),.014,STEEL)]
    for s in(-1,1):
        o+=[cyl((s*.66,0,0),(s*.68,0,0),.035,STEEL),cyl((s*.68,0,0),(s*1.03,0,0),.024,STEEL)]
        for i in range(plates):
            r=.2 if i==0 else .15
            o+=[cyl((s*(.685+.045*i),0,0),(s*(.725+.045*i),0,0),r,IRON,64,.008),cyl((s*(.68+.045*i),0,0),(s*(.73+.045*i),0,0),r*.72,PAD,64,.004)]
    return group(o)
def dumbbell(axis=Y):
    o=[cyl(axis*-.08,axis*.08,.015,STEEL)]
    for s in(-1,1):o+=[cyl(axis*s*.07,axis*s*.15,.055,IRON,6,.01)]
    return group(o)
def bench(cy,L=1.2,x=0,top=.44):
    box((x,cy,top-.035),(.28,L,.07),PAD,.025)
    for s in(-1,1):
        y=cy+s*(L/2-.2);box((x,y,(top-.07)/2),(.06,.06,top-.07),STEEL);box((x,y,.02),(.46,.06,.04),STEEL)
    box((x,cy,.12),(.05,L-.4,.05),STEEL)

def look(prim,sec):
    me=body.data
    import bmesh
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    n0=len(me.vertices);c0=np.array([v.co for v in me.vertices]);ed=np.array([e.vertices[:] for e in me.edges]);dg=np.zeros(n0);np.add.at(dg,ed[:,0],1);np.add.at(dg,ed[:,1],1)
    c=c0.copy()
    for _ in range(40):
        a=np.zeros_like(c);np.add.at(a,ed[:,0],c[ed[:,1]]);np.add.at(a,ed[:,1],c[ed[:,0]]);c=c+.6*(a/np.maximum(dg,1)[:,None]-c)
    gg={g.index:g.name for g in body.vertex_groups};keep=np.zeros(n0)
    for v in me.vertices:
        for g in v.groups:
            if gg[g.group].startswith(("upperleg","lowerleg01","spine","breast","clavicle","shoulder","upperarm","lowerarm01","pelvis","root")):keep[v.index]+=g.weight
    d=(c0-c)*np.clip(keep,0,1)[:,None]*MUSCLE;ln=np.linalg.norm(d,axis=1,keepdims=True);d*=np.minimum(1,.022/np.maximum(ln,1e-9))
    me.vertices.foreach_set("co",(c0+d).ravel());me.update()
    if me.has_custom_normals:
        bpy.context.view_layer.objects.active=body;bpy.ops.mesh.customdata_custom_splitnormals_clear()
    gn={g.index:g.name for g in body.vertex_groups}
    n=len(me.vertices);W={}
    for v in me.vertices:
        for g in v.groups:W.setdefault(gn[g.group].split(".")[0],np.zeros(n))[v.index]+=g.weight
    g=lambda *k:np.clip(sum((W.get(a,np.zeros(n)) for a in k),np.zeros(n)),0,1)
    co=np.array([v.co for v in me.vertices]);no=np.array([v.normal for v in me.vertices]);x,y,z=np.abs(co[:,0]),co[:,1],co[:,2]
    st=lambda a,b,q:(lambda t:t*t*(3-2*t))(np.clip((q-a)/(b-a),0,1))
    band=lambda a,b,q,f=.03:st(a-f,a+f,q)*(1-st(b-f,b+f,q))
    fr=st(-.15,.45,-no[:,1]);bk=st(-.05,.5,no[:,1]);leg=g("upperleg01","upperleg02")
    armw=g("upperarm01","upperarm02","lowerarm01")
    M=dict(quads=leg*fr*band(.535,.87,z,.03),hams=leg*bk*band(.53,.79,z,.04),glutes=bk*band(.80,.985,z,.03)*(1-st(.17,.2,x))*st(-.0,.03,y),
     chest=fr*band(1.235,1.385,z,.022)*(1-st(.15,.2,x))*st(.004,.018,x)*(1-armw),
     delts=np.clip(g("shoulder01","upperarm01")*1.3,0,1)*st(.13,.18,x)*band(1.27,1.46,z,.03),
     tri=g("upperarm02")*bk*band(1.19,1.33,z,.03),bi=g("upperarm02")*fr*band(1.19,1.32,z,.03),
     lats=bk*band(1.1,1.36,z,.04)*st(.02,.05,x)*(1-armw),lowback=bk*band(.98,1.14,z,.03)*(1-st(.09,.12,x)),
     calves=g('lowerleg01','lowerleg02')*bk*band(.24,.45,z,.04),traps=bk*band(1.36,1.5,z,.03)*(1-st(.12,.16,x)),fore=g('lowerarm01','lowerarm02'),reardelt=np.clip(g('shoulder01','upperarm01')*1.3,0,1)*bk*st(.13,.18,x),
     abs=fr*band(.98,1.225,z,.025)*(1-st(.1,.135,x)))
    a=np.zeros(n)
    for m in prim:a=np.maximum(a,M[m])
    for m in sec:a=np.maximum(a,.42*M[m])
    at=me.attributes.new("mus","FLOAT","POINT");at.data.foreach_set("value",a.astype(np.float32))
    m=mat("skin",(.27,.285,.295),.5);nt=m.node_tree;b=nt.nodes["Principled BSDF"]
    t=nt.nodes.new("ShaderNodeAttribute");t.attribute_name="mus"
    r=nt.nodes.new("ShaderNodeMix");r.data_type="RGBA";r.inputs[6].default_value=(.27,.285,.295,1);r.inputs[7].default_value=(.72,.018,.015,1)
    nt.links.new(t.outputs["Fac"],r.inputs[0]);ao=nt.nodes.new("ShaderNodeAmbientOcclusion");ao.inputs["Distance"].default_value=.07;ao.samples=8
    pw=nt.nodes.new("ShaderNodeMath");pw.operation="POWER";pw.inputs[1].default_value=1.5;nt.links.new(ao.outputs["AO"],pw.inputs[0])
    mu=nt.nodes.new("ShaderNodeMix");mu.data_type="RGBA";mu.blend_type="MULTIPLY";mu.inputs[0].default_value=.8;nt.links.new(r.outputs[2],mu.inputs[6]);nt.links.new(pw.outputs[0],mu.inputs[7]);nt.links.new(mu.outputs[2],b.inputs["Base Color"])
    add(body,m);k=body.modifiers.new("s","SUBSURF");k.levels=1;k.render_levels=1

def studio(cam,at,lens=50,res=(640,360),spp=24):
    w=bpy.data.worlds.new("w");S.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.93,.94,.94,1);w.node_tree.nodes["Background"].inputs[1].default_value=.32
    bpy.ops.mesh.primitive_plane_add(size=60);f=bpy.context.object;add(f,mat("floor",(.8,.8,.8),.9));f.is_shadow_catcher=True;S.render.film_transparent=True;S.render.image_settings.color_mode="RGBA"
    def area(l,e,s):
        d=bpy.data.lights.new("a","AREA");d.energy=e;d.size=s;o=bpy.data.objects.new("a",d);S.collection.objects.link(o);o.location=V(at)+V(l);o.rotation_euler=(V(at)-o.location).to_track_quat('-Z','Y').to_euler()
    c=(V(cam)-V(at)).normalized();side=Z.cross(c)
    area(side*2.7+c*.5+Z*2.3,150,1.5);area(-side*3+c*.6+Z*1.2,28,1.5);area(-c*2.6-side*1.2+Z*2.2,80,1.6)
    d=bpy.data.cameras.new("c");d.lens=lens;o=bpy.data.objects.new("c",d);S.collection.objects.link(o);o.location=cam;o.rotation_euler=(V(at)-V(cam)).to_track_quat('-Z','Y').to_euler();S.camera=o
    S.render.engine='CYCLES';p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='METAL';p.get_devices()
    for q in p.devices:q.use=q.type=='METAL'
    S.cycles.device='GPU';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=4
    S.render.use_persistent_data=True
    S.render.resolution_x,S.render.resolution_y=res;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'

FOOT=H["foot.L"].z
def leg(s,x,y,z=None,pole=None,yaw=12,pitch=0,**k):
    g=1 if s=="L" else -1
    d=dict(ankle=V((g*x,y,FOOT if z is None else z)),pole=pole or V((g*.25,-1,0)),foot=rz(g*yaw)@rx(pitch));d.update(k);return d
def hand(s,at,h,pole,k=None,**o):
    g=1 if s=="L" else -1
    d=dict(at=V(at),h=V(h),k=V(k) if k else V((g,0,0)),pole=V(pole));d.update(o);return d
MUSCLE=1.1

def bench_x(cy,L=1.1,top=.44):
    box((0,cy,top-.035),(L,.28,.07),PAD,.025)
    for s in(-1,1):
        x=s*(L/2-.2);box((x,cy,(top-.07)/2),(.06,.06,top-.07),STEEL);box((x,cy,.02),(.06,.46,.04),STEEL)
    box((0,cy,.12),(L-.4,.05,.05),STEEL)
def incline_bench(y0,ang,top=.44,L=.85):
    box((0,y0-.16,top-.035),(.30,.34,.07),PAD,.025)
    a=math.radians(ang);o=box((0,y0+.03+math.cos(a)*L/2,top+.0+math.sin(a)*L/2),(.28,L,.07),PAD,.025);o.rotation_euler=(a,0,0)
    box((0,y0+.1,top/2-.03),(.06,.06,top-.06),STEEL);box((0,y0+.15,.02),(.06,1.0,.04),STEEL)
    for y in(y0-.35,y0+.65):box((0,y,.02),(.5,.06,.04),STEEL)
    cyl((0,y0+.55,.03),(0,y0+.03+math.cos(a)*L*.6,top-.04+math.sin(a)*L*.6),.02,STEEL)
def put(o,at,axis=Y):
    o.location=at;o.rotation_mode='QUATERNION';o.rotation_quaternion=Y.rotation_difference(V(axis).normalized())
def pin(P,rest,target,b="spine01"):
    P["root"]=P["root"]+(V(target)-rig_pt(P,rest,b));return P
