import bpy, bmesh, math, json, sys, time, os
from mathutils import Vector
TEX = '/tmp/claude-0/s/088889219914/scratchpad/sites/out/'

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mcache.clear()

# ---------- materials ----------
def mat(name, base=(0.8,0.8,0.8), metal=0.0, rough=0.5, coat=0.0, coat_r=0.03, aniso=0.0, spec=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = coat_r
    b.inputs['Anisotropic'].default_value = aniso
    b.inputs['Specular IOR Level'].default_value = spec
    return m

FINISH = {
  'silver': dict(base=(0.80,0.80,0.81), metal=1, rough=0.44, aniso=0.2),
  'space':  dict(base=(0.10,0.10,0.11), metal=1, rough=0.38, aniso=0.3),
  'gold':   dict(base=(0.93,0.80,0.62), metal=1, rough=0.30, aniso=0.4),
  'midnight': dict(base=(0.06,0.08,0.12), metal=1, rough=0.36, aniso=0.3),
}
_mcache = {}
def metal_mat(f):
    if f not in _mcache: _mcache[f] = mat('metal_'+f, **FINISH[f])
    return _mcache[f]
def glass_black():
    if 'gb' not in _mcache: _mcache['gb'] = mat('glassblack', base=(0.004,0.004,0.005), rough=0.06, coat=0.3, coat_r=0.03)
    return _mcache['gb']
def key_mat():
    if 'key' not in _mcache: _mcache['key'] = mat('key', base=(0.012,0.012,0.014), rough=0.55)
    return _mcache['key']

def screen_mat(img, strength=1.0):
    m = bpy.data.materials.new('scr_'+img); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(TEX+img+'.png'); t.interpolation = 'Cubic'
    b.inputs['Base Color'].default_value = (0,0,0,1)
    b.inputs['Roughness'].default_value = 0.05
    b.inputs['Coat Weight'].default_value = 0.0
    b.inputs['Specular IOR Level'].default_value = 0.18
    b.inputs['Roughness'].default_value = 0.08
    b.inputs['Emission Strength'].default_value = strength
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    return m

# ---------- geometry ----------
def rrect_bm(w, h, r, seg=14):
    bm = bmesh.new()
    vs = [bm.verts.new((x*w/2, y*h/2, 0)) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    f = bm.faces.new(vs)
    bmesh.ops.bevel(bm, geom=vs, offset=r, segments=seg, affect='VERTICES', profile=0.5)
    return bm

def set_uv_planar(me, w, h):
    uv = me.uv_layers.new(name='UV')
    for poly in me.polygons:
        for li in poly.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co
            uv.data[li].uv = (v.x/w+0.5, v.y/h+0.5)

def obj_from_bm(name, bm, m=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if m: o.data.materials.append(m)
    return o

def smooth(o, angle=35):
    for p in o.data.polygons: p.use_smooth = True
    mod = o.modifiers.new('sba', 'NODES')
    try:
        bpy.context.view_layer.objects.active = o; o.select_set(True)
        o.modifiers.remove(mod)
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))
    except Exception as e:
        print('smooth fallback', e)
    o.select_set(False)

def slab(name, w, h, r, t, edge, m, seg=14):
    """rounded-rect slab, bottom at z=0, top at z=t"""
    bm = rrect_bm(w, h, r, seg)
    res = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
    for v in [e for e in res['geom'] if isinstance(e, bmesh.types.BMVert)]: v.co.z += t
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = obj_from_bm(name, bm, m)
    b = o.modifiers.new('bev', 'BEVEL'); b.width = edge; b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); b.profile = 0.6
    b.harden_normals = False
    smooth(o)
    return o

def flat_rrect(name, w, h, r, m, uv=False, seg=14):
    bm = rrect_bm(w, h, r, seg); o = obj_from_bm(name, bm, m)
    if uv: set_uv_planar(o.data, w, h)
    return o

def parent(c, p): c.parent = p

# ---------- devices ----------
def laptop(img, finish='silver', lid_deg=112, name='laptop'):
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    M = metal_mat(finish)
    BW, BD, BT = 0.312, 0.221, 0.0115
    base = slab(name+'_base', BW, BD, 0.012, BT, 0.0028, M); parent(base, root)
    # keyboard well + keys
    kw_y = 0.034   # keyboard centre y (towards hinge = +y)
    well = flat_rrect(name+'_well', 0.272, 0.112, 0.004, mat('well', base=(0.02,0.02,0.022), rough=0.6) if finish!='silver' else mat('well', base=(0.035,0.035,0.037), rough=0.6))
    well.location = (0, kw_y, BT+0.00005); parent(well, root)
    pitch = 0.0186; kh = 0.0158
    rows = [(14, 0.0105), (14, kh), (14, kh), (13, kh), (12, kh), (None, kh)]
    y = kw_y + 0.112/2 - 0.006
    keys = []
    for ri,(n,hh) in enumerate(rows):
        y -= hh/2
        if n is None:
            widths = [0.0158]*4 + [0.096] + [0.0158]*4
        else:
            widths = [ (0.268 - (n-1)*0.0028)/n ]*n
        x = -0.134
        for kw in widths:
            k = slab(f'{name}_k{ri}_{len(keys)}', kw, hh, 0.0016, 0.0009, 0.0004, key_mat(), seg=4)
            k.location = (x+kw/2, y, BT); parent(k, root); keys.append(k); x += kw + 0.0028
        y -= hh/2 + 0.0028
    tp = slab(name+'_tp', 0.13, 0.08, 0.006, 0.0002, 0.0001, mat('tp_'+finish, **{**FINISH[finish], 'rough': FINISH[finish]['rough']-0.12}), seg=10)
    tp.location = (0, -0.063, BT); parent(tp, root)
    # hinge pivot
    hinge = bpy.data.objects.new(name+'_hinge', None); bpy.context.collection.objects.link(hinge)
    hinge.location = (0, BD/2 - 0.004, BT); parent(hinge, root)
    LW, LH, LT = BW, 0.215, 0.006
    lid = slab(name+'_lid', LW, LH, 0.011, LT, 0.0018, M)
    lid.location = (0, LH/2, -LT); parent(lid, hinge)   # inner face at z=0 of hinge local, lid extends +y then rotate
    bez = flat_rrect(name+'_bez', LW-0.003, LH-0.003, 0.0095, glass_black()); bez.location = (0, LH/2, 0.00012); parent(bez, hinge)
    # display 16:10
    sw = 0.296; sh = sw/1.6
    disp = flat_rrect(name+'_disp', sw, sh, 0.004, screen_mat(img, 1.0), uv=True, seg=6)
    disp.location = (0, LH/2 + 0.0035, 0.00025); parent(disp, hinge)
    # flip: lid local +z must face the user (-y in world when open). Rotate hinge about X.
    # lid lies in hinge XY-plane facing +z. Open angle: rotate so plane stands up.
    hinge.rotation_euler = (math.radians(lid_deg), 0, math.radians(180))
    # after 180 z flip, lid extends towards -y (over keyboard) – so instead build: rotate X only
    hinge.rotation_euler = (math.radians(180 - lid_deg), 0, 0)
    # we want lid going UP and back: point local +y -> world +z, local +z -> world -y (towards viewer). rotation about X by +90 maps y->z, z->-y. lid_deg=90 means vertical.
    hinge.rotation_euler = (math.radians(lid_deg - 0), 0, 0)
    # feet hidden, done
    return root

def phone(img, finish='space', name='phone'):
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    M = metal_mat(finish)
    PW, PH, PT = 0.0716, 0.1476, 0.0083
    body = slab(name+'_body', PW, PH, 0.0115, PT, 0.0022, M, seg=20); body.location = (0,0,-PT/2); parent(body, root)
    front = flat_rrect(name+'_front', PW-0.0012, PH-0.0012, 0.011, glass_black(), seg=20); front.location = (0,0,PT/2+0.00008); parent(front, root)
    sw, sh = PW-0.0046, PH-0.0046
    d = flat_rrect(name+'_disp', sw, sh, 0.0092, screen_mat(img, 1.0), uv=True, seg=20); d.location = (0,0,PT/2+0.00016); parent(d, root)
    isl = flat_rrect(name+'_isl', 0.0185, 0.0054, 0.0027, mat('isl', base=(0,0,0), rough=0.2), seg=8); isl.location = (0, PH/2-0.0083, PT/2+0.00024); parent(isl, root)
    # back glass + camera
    bk = flat_rrect(name+'_back', PW-0.0012, PH-0.0012, 0.011, mat('back_'+finish, base=FINISH[finish]['base'], rough=0.45, coat=0.6), seg=20)
    bk.location = (0,0,-PT/2-0.00008); bk.rotation_euler = (math.pi,0,0); parent(bk, root)
    cam = slab(name+'_camisl', 0.034, 0.034, 0.008, 0.0012, 0.0005, mat('camisl', base=FINISH[finish]['base'], rough=0.3, coat=1), seg=10)
    cam.rotation_euler = (math.pi,0,0); cam.location = (-PW/2+0.0215, PH/2-0.0215, -PT/2); parent(cam, root)
    # side buttons
    for yy,ln in [(0.035,0.012),(0.012,0.018),(-0.012,0.018)]:
        bpy.ops.mesh.primitive_cube_add(size=1); bt = bpy.context.object
        bt.scale = (0.0012, ln, 0.0028); bt.location = (-PW/2-0.0003 if yy<0.03 else PW/2+0.0003, yy, 0); bt.data.materials.append(M); parent(bt, root)
    return root


def slate(img, W, H, T, r, dw, dh, dr, finish, name, island=None):
    """generic flat device: front face +z, centred at origin"""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    M = metal_mat(finish)
    body = slab(name+'_body', W, H, r, T, min(0.0022, T*0.3), M, seg=20); body.location = (0,0,-T/2); parent(body, root)
    fr = flat_rrect(name+'_front', W-0.0012, H-0.0012, r-0.0006, glass_black(), seg=20); fr.location = (0,0,T/2+0.00008); parent(fr, root)
    d = flat_rrect(name+'_disp', dw, dh, dr, screen_mat(img, 1.0), uv=True, seg=16); d.location = (0,0,T/2+0.00016); parent(d, root)
    bk = flat_rrect(name+'_back', W-0.0012, H-0.0012, r-0.0006, metal_mat(finish), seg=20); bk.location = (0,0,-T/2-0.00008); bk.rotation_euler = (math.pi,0,0); parent(bk, root)
    return root

def tablet(img, finish='space', name='tablet'):
    return slate(img, 0.2476, 0.1785, 0.0061, 0.018, 0.2336, 0.2336/1.4314, 0.010, finish, name)

def monitor(img, finish='silver', name='monitor', tilt=4):
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    M = metal_mat(finish)
    PW, PH, PT, CH = 0.548, 0.418, 0.0115, 0.062   # panel w, h, thickness, chin height
    panel = bpy.data.objects.new(name+'_panel', None); bpy.context.collection.objects.link(panel); parent(panel, root)
    panel.location = (0, 0, 0.075 + PH/2); panel.rotation_euler = (math.radians(90 - tilt), 0, 0)
    body = slab(name+'_pbody', PW, PH, 0.014, PT, 0.0025, M, seg=16); body.location = (0,0,-PT); parent(body, panel)
    gh = PH - CH; gy = PH/2 - gh/2
    gl = flat_rrect(name+'_glass', PW-0.003, gh-0.0015, 0.012, glass_black(), seg=16); gl.location = (0, gy, 0.0001); parent(gl, panel)
    dw = 0.522; dh = dw/1.6
    d = flat_rrect(name+'_disp', dw, dh, 0.002, screen_mat(img, 1.0), uv=True, seg=6); d.location = (0, gy, 0.0002); parent(d, panel)
    foot = slab(name+'_foot', 0.17, 0.155, 0.02, 0.006, 0.0018, M, seg=10); foot.location = (0, 0.06, 0); parent(foot, root)
    arm = slab(name+'_arm', 0.15, 0.26, 0.004, 0.006, 0.0015, M, seg=6)
    arm.rotation_euler = (math.radians(108), 0, 0); arm.location = (0, 0.075, 0.125); parent(arm, root)
    return root

def keyboard(finish='silver', name='kb'):
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    M = metal_mat(finish)
    W, D = 0.279, 0.114
    base = slab(name+'_base', W, D, 0.008, 0.007, 0.0025, M, seg=8); parent(base, root)
    km = mat('kbkey', base=(0.92,0.92,0.92), rough=0.45) if finish == 'silver' else key_mat()
    y = D/2 - 0.008; kh = 0.0165
    rows = [(14, 0.009), (14, kh), (14, kh), (13, kh), (12, kh), (None, kh)]
    for ri,(n,hh) in enumerate(rows):
        y -= hh/2
        widths = [0.0165]*4 + [0.1] + [0.0165]*4 if n is None else [(W - 0.016 - (n-1)*0.0028)/n]*n
        x = -W/2 + 0.008
        for kw in widths:
            k = slab(f'{name}_k{ri}_{x:.3f}', kw, hh, 0.0017, 0.0012, 0.0005, km, seg=4); k.location = (x+kw/2, y, 0.007); parent(k, root); x += kw + 0.0028
        y -= hh/2 + 0.0024
    return root

# ---------- scene / lights ----------
def area(name, loc, rot, size, energy, color=(1,1,1), cam_vis=False, shape='RECTANGLE', size_y=None):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = energy; l.color = color; l.shape = shape; l.size = size
    if size_y: l.size_y = size_y
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    o.visible_camera = cam_vis
    return o

def look_at(o, target):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def setup(P):
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = P.get('samples', 128); s.cycles.use_denoising = True
    try: s.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception: pass
    s.cycles.max_bounces = 8
    s.render.resolution_x, s.render.resolution_y = P.get('res', [1600, 1200])
    s.render.film_transparent = True
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.color_depth = '16'
    try: s.view_settings.view_transform = 'Khronos PBR Neutral'
    except Exception: s.view_settings.view_transform = 'Standard'
    s.view_settings.exposure = P.get('exposure', 0.0)
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs['Strength'].default_value = P.get('world_s', 0.55)
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0])
    # Generated for world is direction-based (0..1); use Normal-ish: map z of direction
    nt.links.new(tc.outputs['Normal'], sep.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1; mr.inputs['From Max'].default_value = 1
    nt.links.new(sep.outputs['Z'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], ramp.inputs['Fac'])
    E = ramp.color_ramp.elements; E[0].position = 0.36; E[0].color = (0.06,0.06,0.065,1); E[1].position = 0.72; E[1].color = (*P.get('world', (1.0,0.98,0.95)), 1)
    nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
    # floor shadow catcher
    if P.get('floor', True):
        bpy.ops.mesh.primitive_plane_add(size=6); f = bpy.context.object; f.is_shadow_catcher = True
        f.location.z = P.get('floor_z', 0)
    # camera
    cd = bpy.data.cameras.new('cam'); cd.lens = P.get('lens', 70)
    if P.get('dof'):
        cd.dof.use_dof = True; cd.dof.aperture_fstop = P['dof']; cd.dof.focus_distance = (Vector(P['cam'])-Vector(P['target'])).length
    c = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(c); s.camera = c
    c.location = P['cam']; look_at(c, P['target'])
    # lights: key softbox, rim, top strip, fill card
    L = P.get('lights', {})
    k = area('key', L.get('key_pos', (-1.2, -0.9, 1.4)), (0,0,0), 1.4, L.get('key', 90), L.get('key_col', (1,0.97,0.92)), size_y=0.9); look_at(k, P['target'])
    r = area('rim', L.get('rim_pos', (1.1, 1.0, 0.6)), (0,0,0), 0.8, L.get('rim', 70), L.get('rim_col', (1,0.62,0.32)), size_y=0.3); look_at(r, P['target'])
    t = area('top', (0, 0.1, 1.6), (0,0,0), 2.4, L.get('top', 25), (1,1,1), size_y=0.25); look_at(t, P['target'])
    fl = area('fill', L.get('fill_pos', (1.2, -1.2, 0.4)), (0,0,0), 1.0, L.get('fill', 12), (0.9,0.94,1)); look_at(fl, P['target'])
    return c

def place(o, loc=(0,0,0), rot=(0,0,0), scale=1):
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; o.scale = (scale,)*3

def run(P):
    reset(); setup(P)
    for d in P.get('laptops', []):
        o = laptop(d['img'], d.get('fin','silver'), d.get('lid', 112), name='lap%d' % id(d)); place(o, d.get('loc',(0,0,0)), d.get('rot',(0,0,0)), d.get('scale',1))
    for d in P.get('monitors', []):
        o = monitor(d['img'], d.get('fin','silver'), name='mon%d' % id(d)); place(o, d.get('loc',(0,0,0)), d.get('rot',(0,0,0)), d.get('scale',1))
    for d in P.get('tablets', []):
        o = tablet(d['img'], d.get('fin','space'), name='tab%d' % id(d)); place(o, d.get('loc',(0,0,0)), d.get('rot',(0,0,0)), d.get('scale',1))
    for d in P.get('keyboards', []):
        o = keyboard(d.get('fin','silver'), name='kb%d' % id(d)); place(o, d.get('loc',(0,0,0)), d.get('rot',(0,0,0)), d.get('scale',1))
    for d in P.get('phones', []):
        o = phone(d['img'], d.get('fin','space'), name='ph%d' % id(d)); place(o, d.get('loc',(0,0,0)), d.get('rot',(0,0,0)), d.get('scale',1))
    s = bpy.context.scene; s.render.filepath = P['out']
    t = time.time(); bpy.ops.render.render(write_still=True); print('RENDERED', P['out'], round(time.time()-t,1), 's')

if __name__ == '__main__':
    jobs = json.load(open(sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else sys.argv[1]))
    only = sys.argv[2:] if '--' not in sys.argv else []
    for P in jobs:
        if only and P['name'] not in only: continue
        P['out'] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', P['name'] + '.png')
        run(P)
