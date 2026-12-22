(()=>{const h=document.querySelector('.hero'),v=h.querySelector('video'),r=h.querySelector('input'),s=h.querySelector('#s'),p=h.querySelector('.pic'),F=30,HIT=24,REST=25,END=46;let f=REST,want=null,run=0,ready=0,x0=null,f0;
const show=n=>{f=Math.max(0,Math.min(END,Math.round(n)));r.value=f;const k=f>=HIT;s.textContent=k?6:0;h.classList.toggle('hit',k)};
const seek=n=>{show(n);if(!ready)return load();want=f;if(!v.seeking)go()};const go=()=>{if(want===null)return;const t=(want+.5)/F;want=null;v.currentTime=t};v.addEventListener('seeked',go);
const stop=()=>{run=0;v.pause()};
const back=()=>{let n=END;const t0=performance.now();const step=t=>{if(run!==2)return;n=END-(END-REST)*Math.min(1,(t-t0)/900);seek(n);if(n>REST)requestAnimationFrame(step);else run=0};run=2;requestAnimationFrame(step)};
const tick=()=>{if(run!==1)return;show(v.currentTime*F-.4);if(v.ended||f>=END){v.pause();return back()}requestAnimationFrame(tick)};
const play=()=>{if(x0!==null)return;v.currentTime=0;v.play().then(()=>{v.classList.add('on');run=1;tick()}).catch(()=>{v.classList.add('on');seek(REST)})};
let loading=0,auto=0;const load=()=>{if(loading)return;loading=1;v.src=v.dataset[matchMedia('(max-width:820px),(max-aspect-ratio:1/1)').matches?'s':'l'];v.load()};
v.addEventListener('loadeddata',()=>{ready=1;if(auto&&f===REST)play();else{v.classList.add('on');seek(f)}},{once:true});
r.addEventListener('input',()=>{auto=0;stop();seek(+r.value)});
p.addEventListener('pointerdown',e=>{auto=0;stop();x0=e.clientX;f0=f;p.setPointerCapture(e.pointerId);load()});p.addEventListener('pointermove',e=>{if(x0!==null)seek(f0+(e.clientX-x0)/p.clientWidth*70)});for(const n of['pointerup','pointercancel'])p.addEventListener(n,()=>x0=null);
show(REST);const c=navigator.connection;if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&!(c&&c.saveData))addEventListener('load',()=>{auto=1;setTimeout(load,700)});
document.addEventListener('click',e=>{const d=document.querySelector('.lang[open]');if(d&&!d.contains(e.target))d.open=false})})()
