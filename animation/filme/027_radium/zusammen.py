# Einzelbilder aller Szenen in eine Reihe legen (fehlen sie, aus szenen/*.mp4 holen). zusammen.py <Rechenordner> <Zielordner>
import os, re, subprocess, sys
R, Z = sys.argv[1:3]; os.makedirs(Z, exist_ok=True); ZEIT = eval(re.search(r'^ZEIT = (.*)$', open('szenen3d.py').read(), re.M).group(1))
for s, (a, b) in ZEIT.items():
    n0, n1 = round(a * 24), round(b * 24); d = f'{R}/{s}'
    if not all(os.path.exists(f'{d}/{i:04d}.png') for i in range(n1 - n0)): os.makedirs(d, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'szenen/{s}.mp4', '-start_number', '0', f'{d}/%04d.png'], check=True)
    for i in range(n1 - n0):
        q = f'{Z}/{n0 + i:04d}.png'
        if os.path.lexists(q): os.remove(q)
        os.symlink(os.path.abspath(f'{d}/{i:04d}.png'), q)
print(len(os.listdir(Z)), 'Bilder')
