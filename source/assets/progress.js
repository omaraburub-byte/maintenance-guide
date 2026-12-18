/* Maintenance.guide: overall progress, saved in this browser (localStorage), per device.
   Counts the lecture slides you have ticked plus the topics you have read to the end. */
(()=>{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const get=k=>{try{return new Set(JSON.parse(localStorage.getItem(k)||"[]"))}catch(e){return new Set()}};
const put=(k,s)=>{try{localStorage.setItem(k,JSON.stringify([...s]))}catch(e){}};
const slugOf=h=>(h.split("#")[0].split("?")[0].split("/").pop()||"index.html").replace(/\.html$/,"");
const topics=$$("#side .part li a").map(a=>({slug:slugOf(a.getAttribute("href")),el:a}));
const parts=$$("#side .part").map(p=>({name:$("h4",p).textContent.replace(/^PART\s*\d+\s*/i,"").trim(),num:($("h4 .mono",p)||{}).textContent||"",slugs:$$("li a",p).map(a=>slugOf(a.getAttribute("href")))}));
const NS=(window.MG_SLIDES&&MG_SLIDES.ids||[]).length;
const here=slugOf(location.pathname);
let read=get("mg-read");

/* mark this topic as read once you reach the end of the page */
if(topics.some(t=>t.slug===here)){
  const check=()=>{
    if(innerHeight+scrollY>=document.documentElement.scrollHeight-320&&!read.has(here)){read.add(here);put("mg-read",read);paint()}
  };
  addEventListener("scroll",check,{passive:true});setTimeout(check,600);
}

function paint(){
  read=get("mg-read");
  const sl=get("mg-slides"),ids=(window.MG_SLIDES&&MG_SLIDES.ids)||[];
  const sd=ids.filter(i=>sl.has(i)).length, tr=topics.filter(t=>read.has(t.slug)).length;
  const tot=NS+topics.length, pct=tot?Math.round(100*(sd+tr)/tot):0;
  const chip=$("#progChip");if(chip){chip.textContent=pct+"%";chip.classList.toggle("full",pct>=100)}
  topics.forEach(t=>t.el.classList.toggle("read",read.has(t.slug)));
  const P=$("#pcPct");if(P){
    P.textContent=pct+"%";$("#pcBar").style.width=pct+"%";
    const labs=get("mg-labs").size;
    $("#pcLine").textContent=`Slides ${sd} / ${NS} · Topics ${tr} / ${topics.length} · Lab exercises solved ${labs}`;
    $("#pcParts").innerHTML=parts.map(p=>{const n=p.slugs.filter(s=>read.has(s)).length;
      return `<li class="${n===p.slugs.length?"ok":""}"><span class="mono">${p.num}</span><b>${p.name}</b><i>${n} / ${p.slugs.length}</i></li>`}).join("");
  }
}
const R=$("#pcReset");
if(R)R.onclick=()=>{if(!confirm("Reset all progress saved on this device?"))return;["mg-read","mg-slides","mg-slides-off"].forEach(k=>{try{localStorage.removeItem(k)}catch(e){}});read=new Set();paint();location.reload()};
addEventListener("storage",paint);
paint();setInterval(paint,1500);
})();
