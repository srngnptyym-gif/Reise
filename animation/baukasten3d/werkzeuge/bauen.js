// node werkzeuge/bauen.js <film>      fuegt src/ und filme/<film>/film.js zu filme/<film>/bau.js zusammen
const {path,W,filmDir}=require('./gemeinsam.js');const d=filmDir(process.argv[2]);
try{require('fs').chmodSync(path.join(W,'node_modules/@esbuild/linux-x64/bin/esbuild'),0o755)}catch{}
require('esbuild').build({entryPoints:[path.join(W,'src/main.js')],bundle:true,outfile:path.join(d,'bau.js'),logLevel:'warning',plugins:[{name:'film',setup(b){b.onResolve({filter:/^FILM$/},()=>({path:path.join(d,'film.js')}));b.onResolve({filter:/opentype/},a=>a.kind==='entry-point'?null:{path:require.resolve('opentype.js')})}}]}).then(()=>console.log('gebaut')).catch(()=>process.exit(1));
