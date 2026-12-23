"""Export for the 3D viewer:  python src/export3d.py body | <exercise id> [<mistake id>]
3d/body.glb         the skinned body, one vertex colour: R = muscle index / 255, G = muscle mask, B = crease shade
3d/<id>.glb         one full rep on the same skeleton (no skin) plus the equipment
"""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
args=sys.argv[1:];sys.argv=sys.argv[:1]
from exercises import *
import muscles
os.makedirs("3d",exist_ok=True)
KW=dict(export_format="GLB",use_selection=True,export_yup=True,export_apply=False,export_lights=False,export_cameras=False)
def select(os_):
    bpy.ops.object.select_all(action="DESELECT")
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]
if args[0]=="body":
    look([],[],1);me=body.data;n=len(me.vertices)
    who=np.empty(n,np.int32);me.attributes["who"].data.foreach_get("value",who);mask=np.empty(n,np.float32);me.attributes["mask"].data.foreach_get("value",mask)
    # crease shade: how far each point sits below its smoothed surroundings
    co=np.empty(n*3);me.vertices.foreach_get("co",co);co=co.reshape(-1,3);no=np.empty(n*3);me.vertices.foreach_get("normal",no);no=no.reshape(-1,3)
    ed=np.empty(len(me.edges)*2,int);me.edges.foreach_get("vertices",ed);ed=ed.reshape(-1,2);dg=np.bincount(ed.ravel(),minlength=n)[:,None];c=co.copy()
    for _ in range(6):
        a=np.zeros_like(c);np.add.at(a,ed[:,0],c[ed[:,1]]);np.add.at(a,ed[:,1],c[ed[:,0]]);c=c*.4+.6*a/dg
    cav=np.clip(1-np.maximum(0,((c-co)*no).sum(1))/.0016,0,1)
    for x in [a.name for a in me.attributes if a.name in("mus","fib","mask","who")]:me.attributes.remove(me.attributes[x])
    for x in [a.name for a in me.color_attributes]:me.color_attributes.remove(me.color_attributes[x])
    at=me.color_attributes.new("Color","FLOAT_COLOR","POINT");v=np.stack([np.where(who<0,255,who)/255,mask,cav,np.ones(n)],1).astype(np.float32)
    at.data.foreach_set("color",v.ravel());me.color_attributes.active_color=at
    for u in list(me.uv_layers):me.uv_layers.remove(u)
    m=mat("skin",SKIN,.5);t=m.node_tree.nodes.new("ShaderNodeVertexColor");t.layer_name="Color";m.node_tree.links.new(t.outputs["Color"],m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]);add(body,m);select([arm,body]);bpy.ops.export_scene.gltf(filepath="3d/body.glb",export_animations=False,export_skins=True,export_vertex_color="MATERIAL",export_all_vertex_colors=False,export_morph=False,**KW)
else:
    i=args[0];fn=dict((m[0],m[3]) for m in MISTAKES.get(i,[]))[args[1]] if len(args)>1 else None
    f,_p,_s,_c=CATALOG[i][0]();S.render.fps=20
    n=16;half=[(1-math.cos(math.pi*k/(n-1)))/2 for k in range(n)];keys=[(2*k,t) for k,t in enumerate(half)]+[(2*(n-1)+3+2*k,t) for k,t in enumerate(reversed(half))];keys.append((keys[-1][0]+3,0.))
    eq=[o for o in bpy.data.objects if o not in(arm,body)];mov=[o for o in eq if o.parent is None and o.type=="EMPTY"]
    for o in mov:o.rotation_mode="QUATERNION" if o.rotation_mode=="QUATERNION" else o.rotation_mode
    for k,t in keys:
        P=f(t)
        if fn:fn(P,t)
        pose(P)
        for b in arm.pose.bones:b.keyframe_insert("location",frame=k);b.keyframe_insert("rotation_quaternion",frame=k)
        for o in mov:o.keyframe_insert("location",frame=k);o.keyframe_insert("rotation_quaternion" if o.rotation_mode=="QUATERNION" else "rotation_euler",frame=k)
    for a in bpy.data.actions:
        for c in a.fcurves:
            for q in c.keyframe_points:q.interpolation="LINEAR"
    S.frame_start=0;S.frame_end=keys[-1][0];bpy.data.objects.remove(body);select([arm]+eq)
    bpy.ops.export_scene.gltf(filepath="3d/"+i+("--"+args[1] if fn else "")+".glb",export_animations=True,export_animation_mode="SCENE",export_force_sampling=True,export_frame_step=2,export_optimize_animation_size=True,export_skins=True,**KW)
