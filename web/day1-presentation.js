"use strict";
const slides=[...document.querySelectorAll(".slide")], prev=document.getElementById("previous"), next=document.getElementById("next"), status=document.getElementById("slide-status"), full=document.getElementById("fullscreen");
let current=0;
function show(i){current=Math.max(0,Math.min(slides.length-1,i));slides.forEach((s,n)=>s.hidden=n!==current);status.textContent=(current+1)+" / "+slides.length;prev.disabled=current===0;next.disabled=current===slides.length-1;window.scrollTo(0,0);}
document.getElementById("controls").hidden=false;document.body.classList.add("presenting");
prev.onclick=()=>show(current-1);next.onclick=()=>show(current+1);
document.getElementById("print").onclick=()=>window.print();
if(!document.documentElement.requestFullscreen)full.hidden=true;
full.onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen();}catch(_){}};
document.addEventListener("fullscreenchange",()=>{full.textContent=document.fullscreenElement?"Exit fullscreen":"Fullscreen";});
document.addEventListener("keydown",e=>{if(e.ctrlKey||e.altKey||e.metaKey||e.shiftKey)return;const map={ArrowRight:current+1,PageDown:current+1,ArrowLeft:current-1,PageUp:current-1,Home:0,End:slides.length-1};if(Object.prototype.hasOwnProperty.call(map,e.key)){e.preventDefault();show(map[e.key]);}});
const toolbar=document.querySelector(".toolbar");
function measureToolbar(){document.documentElement.style.setProperty("--toolbar-height",toolbar.getBoundingClientRect().height+"px");}
measureToolbar();
if(typeof ResizeObserver!=="undefined")new ResizeObserver(measureToolbar).observe(toolbar);
window.addEventListener("resize",measureToolbar);
document.addEventListener("fullscreenchange",measureToolbar);
show(0);
