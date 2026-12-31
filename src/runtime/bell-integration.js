'; let overlay=null,frame=null,paused=false;
function close(){if(!overlay)return;overlay.remove();overlay=null;frame=null;if(paused){const p=document.querySelector('#screen main [data-do="pause"]'); if(p && p.getAttribute('aria-label')==='ادامه')p.click();}paused=false}
function open(){if(overlay)return;const screen=document.getElementById('screen');if(!screen)return;
const p=screen.querySelector('main [data-do="pause"]');if(p&&p.getAttribute('aria-label')==='توقف حرکت'){p.click();paused=true}
overlay=document.createElement('div');overlay.id='bell-reconstruction-overlay';Object.assign(overlay.style,{position:'absolute',inset:'0',zIndex:'999999',background:'#112e31',overflow:'hidden',borderRadius:'0'});
frame=document.createElement('iframe');frame.title='آزمایشگاه بل، لحظهٔ کشف ۱۹۴۷';Object.assign(frame.style,{display:'block',width:'100%',height:'100%',border:'0'});frame.setAttribute('allow','fullscreen');overlay.append(frame);screen.append(overlay);frame.srcdoc=new TextDecoder().decode(Uint8Array.from(atob(BELL), c=>c.charCodeAt(0)));frame.focus();
}
window.addEventListener('click', e=>{const b=e.target.closest?.('[data-do="walk"]');if(b&&document.getElementById('screen')?.dataset.id==='bell'){e.preventDefault();e.stopImmediatePropagation();open()}},true);
window.addEventListener('message',e=>{if(frame&&e.source===frame.contentWindow&&e.data==='BELL_RECON_CLOSE')close()});
window.addEventListener('keydown',e=>{if(overlay&&e.key==='Escape'){e.stopImmediatePropagation();e.preventDefault();close()}},true);
window.BELL_COMPARISON={open,close};
})();