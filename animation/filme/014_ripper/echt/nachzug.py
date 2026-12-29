# Wartet auf halb gerechnete Szenen, prüft die Zwischenbilder und rechnet alle unsicheren echt nach. nachzug.py <Ordner> <Szene:Bilder> …
import sys, os, time, shutil, subprocess
HE = os.path.dirname(os.path.abspath(__file__)); Z = sys.argv[1]; offen = [(a.split(':')[0], int(a.split(':')[1])) for a in sys.argv[2:]]; da = lambda s, i: os.path.exists(f'{Z}/{s}/{i:04d}.png')
while offen:
    for s, n in list(offen):
        if not all(da(s, i) for i in range(0, n + (n % 2 == 0), 2)): continue
        P = f'{Z}/../zw3/{s}'; shutil.rmtree(P, ignore_errors=True); os.makedirs(P); [shutil.copy(f'{Z}/{s}/{i:04d}.png', P) for i in range(n + 1) if da(s, i)]
        a = subprocess.run([sys.executable, HE + '/zwischen.py', P, str(n)], capture_output=True, text=True).stdout; L = [int(x) for x in a.split('RECHNEN ' + s)[1].strip().split(',') if x]; L = [i for i in L if i < n]; print(s, 'echt nachrechnen', L, flush=True); offen.remove((s, n))
        if L: subprocess.run([sys.executable, HE + '/szenen14.py', Z, '540', '5', s + ':' + ','.join(f'{i / 24:.4f}' for i in L)], stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT, cwd=HE)
        print(s, 'fertig', flush=True)
    time.sleep(8)
print('NACHZUG FERTIG', flush=True)
