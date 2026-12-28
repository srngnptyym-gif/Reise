# Hände, die Dinge wirklich anfassen: Finger schließen sich, bis sie berühren, und eine Messung sagt, ob irgendwo etwas in etwas steckt.
# Dinge sind einfache Körper in Figur-Achsen (x = links der Person, y hoch, z vorn), Dezimeter:
#   ('netz', BVH, Dicke, Punkte, Vierecke)  ein ganzer Körper, z. B. eine andere Figur
#   ('zyl', Fuß, Achse, Radius, Höhe)  ('stab', a, b, Radius)  ('ebene', Punkt, Normale)  ('kasten', Mitte, halbe Maße, Drehmatrix)
from leute import *
def abstand(p, D):       # Abstand der Punkte zum nächsten Ding, negativ = steckt drin
    p = np.asarray(p, float); A = np.full(len(p), 1e9)
    for d in D:
        if d[0] == 'zyl': _, a, n, r, h = d; n = ein(n); q = p - np.asarray(a, float); y = q @ n; w = np.linalg.norm(q - y[:, None] * n, axis=1); u, v = w - r, np.abs(y - h / 2) - h / 2; s = np.minimum(np.maximum(u, v), 0) + np.hypot(np.maximum(u, 0), np.maximum(v, 0))
        elif d[0] == 'stab': _, a, b, r = d; a, b = np.asarray(a, float), np.asarray(b, float); c = b - a; u = np.clip((p - a) @ c / (c @ c), 0, 1); s = np.linalg.norm(p - a - u[:, None] * c, axis=1) - r
        elif d[0] == 'netz': s = np.array([(lambda h: (Vector(q) - h[0]).dot(h[1]) if h[3] < .9 else h[3])(d[1].find_nearest(Vector(q))) for q in p]) - d[2]
        elif d[0] == 'ebene': s = (p - np.asarray(d[1], float)) @ ein(d[2])
        else: _, c, g, R = d; q = np.abs((p - np.asarray(c, float)) @ (np.eye(3) if R is None else R)) - np.asarray(g, float); s = np.minimum(q.max(1), 0) + np.linalg.norm(np.maximum(q, 0), axis=1)
        A = np.minimum(A, s)
    return A
class Hand:
    def __init__(s, k, q):
        s.k, s.q = k, q; W = k.W[:k.nk]; t = np.asarray(W.argmax(1)).ravel(); na = list(k.b); s.teil = {}
        for i, b in enumerate(na):
            if b.endswith('.' + q) and b.startswith(('finger', 'wrist', 'metacarpal')): s.teil[b[:-2]] = np.where(t == i)[0]
        s.ix = np.concatenate(list(s.teil.values())); s.lage = {}; n = 0
        for b, i in s.teil.items(): s.lage[b] = slice(n, n + len(i)); n += len(i)
        s.v, s.W = k.v[s.ix], k.W[s.ix]
    def punkte(s, P, M=None): return s.k.beuge(s.k.pose(P) if M is None else M, s.v, s.W)
    def schliesse(s, P, D, luft=.012, start=-.12, ende=1.25, finger='12345', schritt=.03):
        """Finger von offen nach zu, bis das jeweilige Glied berührt. Gibt faust-Werte je Glied."""
        c = {f: [start] * 3 for f in '12345'}; c.update({f: list(v) if not np.isscalar(v) else [v] * 3 for f, v in P.get('faust' + s.q, {}).items() if f not in finger} if isinstance(P.get('faust' + s.q), dict) else {}); fest = {f: 0 for f in finger}
        while any(fest[f] < 3 for f in finger):
            alt = {f: list(v) for f, v in c.items()}
            for f in finger:
                for j in range(fest[f], 3): c[f][j] += schritt
            a = abstand(s.punkte({**P, 'faust' + s.q: c}), D)
            for f in finger:
                if fest[f] > 2: continue
                m = [a[s.lage[f'finger{f}-{j}']].min() for j in (1, 2, 3)]
                for j in range(2, fest[f] - 1, -1):
                    if m[j] < luft or c[f][j] > ende: c[f] = [alt[f][i] if i <= j else c[f][i] for i in range(3)]; fest[f] = j + 1; break
        for f in finger:       # nichts berührt: wie der Nachbarfinger
            if min(c[f]) > ende - schritt * 2 and f in '345' and str(int(f) - 1) in finger: c[f] = [x + .05 for x in c[str(int(f) - 1)]]
        return {f: tuple(round(float(x), 3) for x in v) for f, v in c.items()}
    def tiefe(s, P=None, D=(), M=None):       # wie tief jedes Teil der Hand in den Dingen steckt (Millimeter, positiv = drin)
        a = abstand(s.punkte(P, M), D); return {b: round(-100 * float(a[l].min()), 1) for b, l in s.lage.items() if a[l].size}
def dinge_netz(D):       # die einfachen Körper als Netze für die Vorschau
    O = []
    for d in D:
        if d[0] == 'zyl': a, n, r, h = np.asarray(d[1], float), ein(d[2]), d[3], d[4]; pr = [(1e-4, 0), (r, 0), (r, h), (1e-4, h)]
        elif d[0] == 'stab': a = np.asarray(d[1], float); n = np.asarray(d[2], float) - a; h = np.linalg.norm(n); n = n / h; r = d[3]; pr = [(max(1e-4, r * math.sin(w)), -r * math.cos(w)) for w in np.linspace(0, math.pi / 2, 5)] + [(max(1e-4, r * math.sin(w)), h - r * math.cos(w)) for w in np.linspace(math.pi / 2, math.pi, 5)]
        elif d[0] == 'netz': O.append((d[3], d[4])); continue
        elif d[0] == 'kasten': V = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * d[2]; V = V @ (np.eye(3) if d[3] is None else d[3]).T + d[1]; O.append((V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])); continue
        else: n = ein(d[2]); x = ein(np.cross(n, [.3, .1, .9])); y = np.cross(n, x); O.append((np.array([np.asarray(d[1]) + 12 * (a * x + b * y) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), [(0, 1, 2, 3)])); continue
        x = ein(np.cross(n, [.31, .17, .93])); y = np.cross(n, x); W = np.linspace(0, 2 * math.pi, 40, endpoint=False); V = np.array([a + n * z + q * (x * math.cos(w) + y * math.sin(w)) for q, z in pr for w in W]); O.append((V, [[i * 40 + j, i * 40 + (j + 1) % 40, (i + 1) * 40 + (j + 1) % 40, (i + 1) * 40 + j] for i in range(len(pr) - 1) for j in range(40)]))
    return O
def griffbild(aus, k, liste, b=300):
    """liste: [(P, Dinge, Blickpunkt, von (Richtung mal Abstand), Brennweite, q)] -> ein Bild mit allen Haltungen nebeneinander, ohne Kleidung"""
    from PIL import Image; bpy.ops.wm.read_factory_settings(use_empty=True); s = szene(b, b, 6); s.world = s.world or bpy.data.worlds.new('w'); s.world.use_nodes = True; s.world.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .62, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = .7
    hm = mat('h', Base_Color=(.72, .42, .32, 1), Roughness=.5); dm = mat('d', Base_Color=(.05, .16, .30, 1), Roughness=.4); tm = mat('t', Base_Color=(.12, .08, .05, 1), Roughness=.6); F = [[a for a, _ in q] for q in k.f['body']]; W = np.asarray(k.W[:k.nk].argmax(1)).ravel(); ar = {i for b_, i in k.nr.items() if b_.startswith(('finger', 'wrist', 'metacarpal', 'lowerarm'))}; F = [q for q in F if all(W[a] in ar for a in q)]; ix = np.array(sorted({a for q in F for a in q})); nr = {a: i for i, a in enumerate(ix)}; F = [[nr[a] for a in q] for q in F]; B_ = []; l = licht((0, 0, 0), (0, 0, 0), 900, (1, 1, 1), 2.)
    for P, D, auf, von, mm, *_ in liste:
        O = [netz('h', B(k.beuge(k.pose(P), k.v[ix], k.W[ix])), F, hm)]; sub(O[0], 1); O += [netz('d', B(V), Q, tm if len(V) == 4 else dm, len(V) > 8) for V, Q in dinge_netz(D)]; ka = kamera(tuple(B(np.array([np.asarray(auf) + von]))[0]), tuple(B(np.array([auf]))[0]), mm, 16.); l.location = tuple(B(np.array([np.asarray(auf) + np.asarray(von) + [2., 5., 0]]))[0]); ziel_auf(l, tuple(B(np.array([auf]))[0])); s.camera = ka
        s.render.filepath = f'{aus}_t.png'; bpy.ops.render.render(write_still=True); B_.append(Image.open(s.render.filepath).convert('RGB')); [bpy.data.objects.remove(o) for o in O + [ka]]
    n = min(5, len(B_)); o = Image.new('RGB', (b * n, b * ((len(B_) - 1) // n + 1))); [o.paste(x, (i % n * b, i // n * b)) for i, x in enumerate(B_)]; o.save(aus + '.jpg', quality=88)
def daumen_suche(H, P, D, luft=.012, wa=range(-60, 76, 15), wb=range(-45, 61, 15), ziel=None):
    """Sucht die Daumenstellung (zur Handfläche, zu den Fingern), bei der die Daumenkuppe anliegt und nichts hineinsteckt. ziel: Punkt, an dem die Kuppe am liebsten sitzt."""
    B_ = []
    for a in wa:
        for b in wb:
            Q = {**P, 'daumen' + H.q: (a, b)}; Q['faust' + H.q] = {**P['faust' + H.q], '1': 0.}; x = abstand(H.punkte(Q), D); l = H.lage; r = [x[l[f'finger1-{j}']] for j in (1, 2, 3)] + [x[l['metacarpal1']]] if 'metacarpal1' in l else [x[l[f'finger1-{j}']] for j in (1, 2, 3)]
            if min(q.min() for q in r) < luft * .3: continue
            Q['faust' + H.q] = {**Q['faust' + H.q], **{'1': H.schliesse(Q, D, luft, 0., 1.3, '1')['1']}}; p = H.punkte(Q); x = abstand(p, D); k = p[l['finger1-3']]; B_.append((float(x[l['finger1-3']].min()) * 3 + abs(a) * .001 + abs(b) * .0012 + (0 if ziel is None else .25 * float(np.linalg.norm(k.mean(0) - np.asarray(ziel)))), (a, b), Q['faust' + H.q]['1'], round(100 * float(x[l['finger1-3']].min()), 1)))
    return sorted(B_, key=lambda q: q[0])[:4]
def fasse(H, P, D, luft=.008, start=0., ende=1.6, ziel=None, schieben=True):
    """Handfläche anlegen (Handgelenk rückt weg, bis nichts mehr drin steckt), Finger schließen, Daumen herumlegen. Gibt die fertige Haltung."""
    q = H.q; P = {**P, 'arm' + q: dict(P['arm' + q])}; n = ein(P['arm' + q]['flaeche']); teil = [b for b in H.lage if b.startswith(('meta', 'wrist'))] + [f'finger{i}-1' for i in range(2, 6)]; P['faust' + q] = {'1': 0., **{f: start for f in '2345'}}; P.pop('daumen' + q, None)
    for _ in range(12 if schieben else 0):
        x = abstand(H.punkte(P), D); t = min(x[H.lage[b]].min() for b in teil if H.lage[b].stop > H.lage[b].start)
        if t >= luft * .5: break
        P['arm' + q]['ziel'] = np.asarray(P['arm' + q]['ziel'], float) - n * (luft - t) * .8
    P['faust' + q] = H.schliesse(P, D, luft, start, ende, '2345'); P['faust' + q]['1'] = 0.; d = daumen_suche(H, P, D, luft, ziel=ziel)
    if d: P['daumen' + q] = d[0][1]; P['faust' + q]['1'] = d[0][2]
    return P
