# schnitt6.py <neue Bilder> <alte Bilder> -> ton/schnitt6.json
import json, os, re, sys; N, A = sys.argv[1:3]; FILM = eval(re.search(r'FILM = (\[.*?\])\nDAUER', open('szenen6.py').read(), re.S).group(1)); B = []; C = []
def hole(o, mp4):
    if not os.path.isdir(o) or not [x for x in os.listdir(o) if not x.endswith('.t.png')]: os.makedirs(o, exist_ok=True); os.system(f'ffmpeg -v error -y -i {mp4} -start_number 0 {o}/%04d.png')
    return len([x for x in os.listdir(o) if not x.endswith('.t.png')])
for (n, a, q), (_, e, _) in zip(FILM, FILM[1:]):
    n0, n1 = round(a * 24), round(e * 24); C.append(n0); o, sch = (f'{N}/{n}', f'szenen6/{n}.mp4') if q is None else (f'{A}/{q[0]}', f'szenen/{q[0]}.mp4'); m = hole(o, sch)
    for i in range(n1 - n0): j = i if q is None else round(q[1] + i * q[2]); B.append(os.path.abspath(f'{o}/{min(j, m - 1):04d}.png'))
json.dump(dict(bilder=B, schnitte=C, stoesse=[[3.46, .7], [4.92, .25], [16.92, 1.], [21.2, .35], [26.66, 1.2], [29.35, .8]], gross=[[13.90, 14.22, '1×'], [14.22, 14.54, '25×'], [14.54, 14.86, '50×'], [14.86, 15.18, '75×'], [15.18, 15.55, '100×']], klein=[[0, 4.7, 'WAHRE GESCHICHTE, 1917']], ende=34.6), open('ton/schnitt6.json', 'w')); print(len(B), 'Bilder,', len(C), 'Schnitte')
