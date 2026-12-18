// Funciones para el navegador integrado (browser_repl) con las que se publica en Cargo.
// Pegar todo este archivo en una llamada de browser_repl (antes: te = await browser.tabs.create('https://parpahernalia.cargo.site/edit/header')).
// Flujo: abrir() → preparar(Z, 'NN', 'archivo.mp4', 'archivo.jpg', 'MM:SS') con Z = salida de `python3 pack.py NN | tail -1`
//        → revisar oldV/oldS/oldD y TRACK/ARCH/SUBES/FIX true → (setMask si hace falta) → guardar('NN', vid) → publicar() → vivo(NN, t, 390, 844) y 1280.
// Ojo: guardar() recarga el editor y compara; si no dice 'identico', comprobar a mano que el código guardado contiene el cambio.

var abrir = async ()=>{
  await te.page.setViewportSize({width:1000,height:796});
  await te.page.goto('https://parpahernalia.cargo.site/edit/header');
  await te.page.waitForTimeout(6000);
  await te.click(600,300); await te.page.waitForTimeout(800); await te.click(902,19);
  let L=0; for (let i=0;i<30;i++){ await te.page.waitForTimeout(1000); L = await te.page.evaluate(()=>{const c=document.querySelector('.CodeMirror.CodeMirror'); return c&&c.CodeMirror? c.CodeMirror.getValue().length:0}); if (L>100000) break; }
  return L; // si sale 0: volver a pulsar </> (te.click(902,19)) y esperar
};

var preparar = async (z, n, vid, spr, dur)=> te.page.evaluate(async ([z,n,vid,spr,dur])=>{
  const bin = Uint8Array.from(atob(z), c=>c.charCodeAt(0));
  const s = await new Response(new Blob([bin]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text();
  const P = JSON.parse(s);
  let v = document.querySelector('.CodeMirror.CodeMirror').CodeMirror.getValue(); const out={len:s.length};
  const pad = n.length===1?'0'+n:n;
  const G='https://aitorbaigorriozcoidi-rgb.github.io/paraphernalia-media/vol'+pad+'/';
  const reV=new RegExp("[^'\"\\s]*Paraphernalia_Vol"+pad+"_[^'\"\\s]*\\.mp4","g");
  const reS=new RegExp("[^'\"\\s]*Paraphernalia_Vol"+pad+"_archivo[^'\"\\s]*\\.jpg","g");
  out.oldV=v.match(reV); out.oldS=v.match(reS);
  v=v.replace(reV,()=>G+vid).replace(reS,()=>G+spr);
  const reD=new RegExp("(\\b"+n+": )'\\d\\d:\\d\\d'","g"); out.oldD=v.match(reD); v=v.replace(reD,(m,a)=>a+"'"+dur+"'");
  const B=String.fromCharCode(92);
  const esc=o=>JSON.stringify(o).replace(/&/g,B+'u0026').replace(/</g,B+'x3c').replace(/>/g,B+'x3e');
  for (const [name,key] of [['TRACK','T'],['ARCH','A'],['SUBES','S'],['FIX','F']]){
    if (!(key in P)) continue;
    const re=new RegExp('(var '+name+' = )(\\{.*\\});');
    const o=JSON.parse(v.match(re)[2]); o[n]=P[key];
    v=v.replace(re,(x,a)=>a+esc(o)+';');
    out[name]=JSON.stringify(JSON.parse(v.match(re)[2])[n])===JSON.stringify(P[key]);
  }
  const M=JSON.parse(v.match(/var MOV = (\{.*\});/)[1]); out.mov=(n in M);
  window.__nv=v; return out;
}, [z,n,vid,spr,dur]);

var setMask = async (n, arr) => te.page.evaluate(([n,arr])=>{
  let s=window.__nv; const B=String.fromCharCode(92); const re=/(var FIX = )(\{.*?\});/;
  const m=s.match(re); const o=JSON.parse(m[2]); const before=JSON.stringify((o.masks||{})[n]);
  o.masks=o.masks||{}; if(arr) o.masks[n]=arr; else delete o.masks[n];
  const j=JSON.stringify(o).replace(/&/g,B+'u0026').replace(/</g,B+'u003c').replace(/>/g,B+'u003e');
  s=s.replace(re,(a,p)=>p+j+';'); window.__nv=s;
  return [before, JSON.stringify(JSON.parse(s.match(re)[2]).masks[n])];
},[n,arr]);

var guardar = async (n, vid)=>{
  await te.page.evaluate(()=>{document.querySelector('.CodeMirror.CodeMirror').CodeMirror.setValue(window.__nv);});
  await te.page.waitForTimeout(800);
  await te.page.getByText('Update',{exact:true}).click();
  await te.page.waitForTimeout(5000);
  await te.page.reload(); await te.page.waitForTimeout(6000);
  await te.click(600,300); await te.page.waitForTimeout(800); await te.click(902,19);
  for (let i=0;i<30;i++){ await te.page.waitForTimeout(1000); const L = await te.page.evaluate(()=>{const c=document.querySelector('.CodeMirror.CodeMirror'); return c&&c.CodeMirror? c.CodeMirror.getValue().length:0}); if (L>100000) break; }
  return te.page.evaluate(([n,vid])=>{const v=document.querySelector('.CodeMirror.CodeMirror').CodeMirror.getValue(); return {contiene: v.includes(vid), arch: JSON.parse(v.match(/var ARCH = (\{.*\});/)[1])[n].length};},[n,vid]);
};

var publicar = async ()=>{
  await te.click(980,100); await te.page.waitForTimeout(1500);
  await te.click(694,133); // «Publish changes»
  for (let i=0;i<30;i++){ await te.page.waitForTimeout(1000); if (await te.page.evaluate(()=>document.body.innerText.includes('Site is up to date'))) return true; }
  return false;
};

var vivo = async (n,t,w,h)=>{ await te.page.setViewportSize({width:w,height:h}); await te.page.goto('https://paraphernalia.tips/?r='+Date.now()+'#vol-'+n); await te.page.waitForTimeout(6000); return te.page.evaluate(async (t)=>{const v=document.querySelector('#pw video'); v.muted=true; try{await v.play();}catch(e){} v.currentTime=t; await new Promise(r=>setTimeout(r,1200)); v.pause(); return {src:v.currentSrc.split('/').pop(), dur:v.duration, rs:v.readyState};}, t); };
// Al acabar: te.page.setViewportSize(null)

var patchTexto = async (n,en,es)=>te.page.evaluate(([n,en,es])=>{
  let s=window.__nv; const B=String.fromCharCode(92);
  const esc=o=>JSON.stringify(o).replace(/&/g,B+'u0026').replace(/</g,B+'x3c').replace(/>/g,B+'x3e');
  const out={};
  for (const name of ['D','TXES']){
    const re=new RegExp('(var '+name+' = )(\\{.*\\});'); const o=JSON.parse(s.match(re)[2]);
    if (name==='D'){ const v=o.vols.find(x=>String(x.n)===n); out.oldEN=v.text.slice(0,50); v.text=en; }
    else { out.oldES=(o[n]||'').slice(0,50); o[n]=es; }
    s=s.replace(re,(x,a)=>a+esc(o)+';');
    const chk=JSON.parse(s.match(re)[2]); out[name]= name==='D'? chk.vols.find(x=>String(x.n)===n).text===en : chk[n]===es;
  }
  window.__nv=s; return out;
},[n,en,es]);

var Z6 = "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";
var EN6 = "In 1988, John Carpenter made a film about a pair of sunglasses. Put them on, and every billboard says what it really means: obey. He signed the script with a false name, Frank Armitage: a disguise, like the ads themselves. In the Reagan years, every wall sold a face, a product, a promise.\n\nStreet advertising is older than cinema: nineteenth-century Paris built columns just to carry posters. In America, the road itself became the page. From 1926, Burma-Shave laid out rhymes along the road: six small signs, one line at a time, like the frames of a film. The whole story in ten seconds. A billboard gets one glance: the picture shouts, the words shrink, and the message hides in the image. In Tacoma, a billboard promised cleaner air, right in front of a pulp mill.\n\nEvery ad is built in layers: type, colour, smiles, promises. Underneath, there is a message it would rather not say out loud. Carpenter's glasses only peeled the layers away.\n\nIn 1930, the typographer Beatrice Warde asked for printing to be like a crystal goblet: transparent, so that you can see the wine. Design can use its tools the way she meant: to hide nothing, and to amplify what a message truly wants to say. Design to reveal, not to disguise.";
var ES6 = "En 1988, John Carpenter hizo una película sobre unas gafas de sol. Te las pones, y cada valla dice lo que de verdad significa: obedece. Firmó el guion con un nombre falso, Frank Armitage: un disfraz, como los propios anuncios. En los años de Reagan, cada pared vendía una cara, un producto, una promesa.\n\nLa publicidad en la calle es más antigua que el cine: el París del siglo XIX levantó columnas solo para llevar carteles. En Estados Unidos, la propia carretera se convirtió en la página. Desde 1926, Burma-Shave colocó rimas a lo largo de la carretera: seis carteles pequeños, un verso cada vez, como los fotogramas de una película. Toda la historia en diez segundos. Una valla tiene una sola mirada: la imagen grita, las palabras se encogen y el mensaje se esconde en la imagen. En Tacoma, una valla prometía un aire más limpio, justo delante de una papelera.\n\nTodo anuncio está hecho de capas: tipografía, color, sonrisas, promesas. Debajo hay un mensaje que preferiría no decir en voz alta. Las gafas de Carpenter solo quitaban las capas.\n\nEn 1930, la tipógrafa Beatrice Warde pidió que la imprenta fuera como una copa de cristal: transparente, para que se vea el vino. El diseño puede usar sus herramientas como ella decía: sin ocultar nada, y amplificando lo que un mensaje quiere comunicar de verdad. Diseñar para revelar, no para disfrazar.";
