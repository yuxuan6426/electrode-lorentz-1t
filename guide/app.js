"use strict";
const navText={zh:{switch:"EN",theme:"深色",light:"浅色"},en:{switch:"中文",theme:"Dark",light:"Light"}};
const c=window.COURSE, all=window.ENTRIES;
const $=id=>document.getElementById(id);
const loc=new URL(location.href);
let en=loc.searchParams.get("lang")==="en", dark=loc.searchParams.has("theme")?loc.searchParams.get("theme")==="dark":matchMedia("(prefers-color-scheme:dark)").matches;
const t=(zh,eng)=>en?eng:zh, pair=a=>a[Number(en)];
const msg=(id,text)=>$(id).textContent=text;
const add=(parent,tag,text,cls)=>{
 const el=document.createElement(tag);
 el.textContent=text;
 if(cls)el.className=cls;
 parent.appendChild(el);
 return el;
};
const toggle=(button,yes)=>button.setAttribute("aria-pressed",String(yes));
const norm=s=>s.normalize("NFKC").toLowerCase().replace(/[\s·–—-]/gu,"");
let selected=all.find(x=>x.id===loc.searchParams.get("id"))||all.find(x=>x.id===c.first)||all[0],mode="question";
function sync(){
 loc.searchParams.set("lang",en?"en":"zh");
 loc.searchParams.set("theme",dark?"dark":"light");
 if(selected)loc.searchParams.set("id",selected.id);
 else loc.searchParams.delete("id");
 loc.hash=location.hash;
 if(location.protocol!=="file:")history.replaceState(null,"",loc);
}
function link(el,url,label){
 el.href=url;el.textContent=label;
}
function prompt(item,cmd){
 const intent=c.drill?(mode==="question"?
 t("只返回题面、题图路径、题号和题源。保留原条件，等我作答后再给提示或解答。","Return only the problem, figure paths, ID and source. Preserve the given conditions. Wait for my attempt before giving hints or solutions."):
 t("只解释选定的"+pair(c.views[mode])+"，标明题源及 answer.origin。","Explain only the requested view ("+pair(c.views[mode])+"). Cite the source and answer.origin.")):
 pair(item.request);
 return t("使用 "+c.repo+" 的本地副本。先读 AGENTS.md，保留已有改动。在仓库根目录运行 "+cmd+"。"+intent+"附上实测命令和出处。"+c.guard[0]+" 执行失败就报告原因。",
 "Use a local checkout of "+c.repo+". Read AGENTS.md and preserve existing changes. From the root run "+cmd+". "+intent+" Cite the command and sources. "+c.guard[1]+" Report any failure.");
}
function pick(){
 msg("confirmation","");
 const panel=$("selection"), methods=$("methods");
 panel.replaceChildren();methods.replaceChildren();
 const none=!selected;
 for(const id of ["copy","prompt-copy"])$(id).disabled=none;
 $("visit").hidden=none;
 if(none){
  add(panel,"b",t("没有找到匹配内容","No matching results"));
  msg("note",t("试试更短的关键词，或清除搜索框。","Shorten or clear the search term."));
  msg("example","—");msg("prompt","—");return;
 }
 const x=selected;
 add(panel,"span",x.id,"tag");
 add(panel,"b",t(x.title,x.en));
 add(panel,"p",c.drill?x.source.section+" · "+x.source.page:pair(x.evidence));
 if(c.drill){
  for(const view of ["question",...x.methods]){
   const b=add(methods,"button",pair(c.views[view]));
   toggle(b,view===mode);
   b.onclick=()=>{mode=view;pick();methods.querySelector('[aria-pressed="true"]').focus({preventScroll:true})};
  }
 }
 const cmd=c.drill?"node cli.mjs show "+x.id+(mode==="question"?"":" "+mode):x.command;
 const note=c.drill?(mode==="question"?t("先独立作答。此命令只取题面和出处。","Try it first. This command retrieves the prompt and source only."):t("这条命令包含所选解答。","This command includes the selected answer.")):pair(x.expected);
 msg("note",note);
 link($("visit"),c.drill?"../?q="+encodeURIComponent(x.id):x.url,c.drill?t("打开练习题 ↗","Open exercise ↗"):t("查看源文件 ↗","Inspect source ↗"));
 msg("example",cmd);msg("prompt",prompt(x,cmd));
}
function find(reset){
 const terms=$("lookup").value.trim().split(/\s+/u).map(norm).filter(Boolean);
 const matches=all.filter(x=>{
  const text=norm([x.id,x.title,x.en,...(x.tags||[]),x.chapter,x.source?.section,x.path].join("|"));
  return terms.every(k=>text.includes(k));
 });
 const exact=matches.find(x=>x.id.toLowerCase()===$("lookup").value.trim().toLowerCase());
 if(exact)selected=exact;
 else if(reset||!matches.includes(selected))selected=matches[0];
 if(reset)mode="question";
 msg("hits",matches.length+" / "+all.length);
 const block=$("items");
 block.replaceChildren();
 for(const x of matches){
  const b=add(block,"button","");
  add(b,"span",x.id,"tag");add(b,"span",t(x.title,x.en));
  toggle(b,x===selected);
  b.onclick=()=>{
   selected=x;mode="question";
   for(const other of block.children)toggle(other,other===b);
   pick();sync();
  };
 }
 const chosen=block.querySelector('[aria-pressed="true"]');
 if(chosen)block.scrollTop=Math.max(0,chosen.offsetTop-block.firstElementChild.offsetTop-50);
 pick();
}
const magnitudeE=1.602176634e-19;
const rad=angle=>angle*Math.PI/180;
const sn=n=>n%180===0?0:Math.sin(rad(n));
const cs=n=>(n-90)%180===0?0:Math.cos(rad(n));
function electrode(alpha,phi,q,speed,electric){
 const m=q*magnitudeE*speed*sn(alpha);
 const fx=-m*sn(phi),fy=m*cs(phi),fz=q*magnitudeE*electric;
 const magnitude=Math.abs(m);
 const angle=magnitude===0&&fz===0?null:Math.atan2(magnitude,Math.abs(fz))*180/Math.PI;
 return {fx,fy,fz,magnitude,angle};
}
const formatted=x=>x===0?"0":x.toExponential(4);
const exact=window.PRODUCT_DATA, angles=[0,30,45,60,90,135,180];
const reportURL=()=>en?"../?lang=en":"../";
let alpha=90,phi=0,q=1,ez=100000,figure=0;
function viewPlanes(){
 const ink="var(--ink)",mute="var(--muted)",rule="var(--line)",orange="var(--accent)",blue="var(--blue)";
 const mark=(x,y,s,col=mute)=>`<text x="${x}" y="${y}" fill="${col}" text-anchor="middle">${s}</text>`;
 const path=(d,col,w=1.5,dash="none")=>`<path d="${d}" stroke="${col}" stroke-width="${w}" stroke-dasharray="${dash}" fill="none"/>`;
 const vector=(angle,length,color)=>{
   if(length<=0)return "";
   const arrow=Math.min(15,length*.35);
   return `<g transform="rotate(${angle})"><path d="M0 0V${-length+arrow*.55}" stroke="${color}" stroke-width="4"/><path d="M0 ${-length}l${-arrow*.47} ${arrow}h${arrow*.94}z" fill="${color}"/></g>`;
 };
 const a=sn(alpha),b=cs(alpha);
 let side=path("M-100 0H100M0 -90V90",mute,1.6);
 side+=path("M0 -72A72 72 0 0 1 0 72",rule,1.5,"3 5");
 side+=path("M-32 47V-58m-6 10 6-10 6 10",ink,2.4)+mark(-49,-33,"v",ink);
 side+=mark(-14,-82,"z",ink)+mark(95,21,"t");
 if(a)side+=path("M0 0 H"+(72*a)+" V"+(-72*b),mute,1.5,"3 4");
 if(alpha>0)side+=path("M0 -30 A30 30 0 0 1 "+(30*a)+" "+(-30*b),mute,2);
 side+=vector(alpha,72,blue);
 let face=path("M-99 0H99M0 -90V90",mute,1.6);
 face+=`<circle r="72" fill="none" stroke="${rule}" stroke-dasharray="4 4" stroke-width="1.6"/>`;
 face+=mark(97,21,"x")+mark(15,-78,"y");
 face+=vector(90-phi,72*a,blue)+vector(q===1?-phi:180-phi,72*a,orange);
 const origin=`<circle r="7" fill="var(--paper)" stroke="${ink}" stroke-width="2"/><circle r="2.5" fill="${ink}"/>`;
 const panel=(g,title)=>`<div><svg viewBox="-110 -100 220 200" role="img" aria-label="${title}">${g}${origin}</svg><div>${title}</div></div>`;
 $("planes").innerHTML=panel(side,t("侧视 · t 为切向","Profile · tangent t"))+panel(face,t("俯视 · 速度朝外","Top · v out of page"));
}
function archiveKey(deg){return [q,deg,phi,ez].join(",")}
function presentEvidence(){
 const hit=exact[archiveKey(alpha)],out=$("rows");
 out.replaceChildren();
 $("snap").hidden=Boolean(hit);out.hidden=!hit;
 if(!hit){
  const nearest=angles.reduce((closest,x)=>Math.abs(x-alpha)<Math.abs(closest-alpha)?x:closest);
  msg("evidence-title",t("这是公式预测","Formula prediction only"));
  msg("source-info",t("原表在 0°、30°、45°、60°、90°、135°、180° 留有记录。当前角度不在其中。","The archives sample 0°, 30°, 45°, 60°, 90°, 135° and 180°. The current angle is between those samples."));
  msg("snap",t("切到原表的 "+nearest+"°","Use archived "+nearest+"°"));
  $("snap").onclick=()=>{alpha=nearest;calculate()};
  return;
 }
 msg("evidence-title",t("两份原表都找到了这一行","Matched in both archives"));
 msg("source-info",t("以下是表中的磁力大小与行号，表头为第 1 行。打开原表可核对三个分量、法向电力和比值。","These are the archived magnetic magnitudes and physical lines, counting the header as line 1. Inspect a row for all components and the ratio."));
 for(const code of ["matlab","wolfram"]){
   const [n,fx,fy,fz,m,fe]=hit[code];
   const item=add(out,"div","","line");
   const a=add(item,"a","");
   link(a,c.repo+"/blob/main/data/"+code+"_forces.csv?plain=1#L"+n,(code==="matlab"?"MATLAB":"Wolfram")+" · L"+n+" ↗");
   add(item,"span",formatted(m)+" N","mono");
 }
}
function calculate(){
 const f=electrode(alpha,phi,q,100,ez);
 $("polar").value=alpha;$("phi").value=phi;$("ez").value=ez;
 for(const b of document.querySelectorAll("[data-charge]"))toggle(b,+b.dataset.charge===q);
 msg("current-params",(q===1?"+":"−")+"e  ·  α = "+alpha+"°  ·  φ = "+phi+"°");
 msg("alpha-val",alpha+"°");
 const direction=f.magnitude?(f.fx?(f.fx>0?"+x":"−x"):(f.fy>0?"+y":"−y")):t("无磁力","No magnetic force");
 msg("direction",f.magnitude?t("磁力沿 ","Force along ")+direction:direction);
 msg("magnitude",formatted(f.magnitude)+" N");
 msg("fx",formatted(f.fx)+" N");msg("fy",formatted(f.fy)+" N");msg("fe",formatted(f.fz)+" N");
 msg("ratio",f.fz?formatted(f.magnitude/Math.abs(f.fz)):f.magnitude?"∞":"—");
 msg("angle",f.angle===null?t("未定义","Undefined"):Number(f.angle.toPrecision(5))+"°");
 msg("angle-note",f.angle===null?t("两力都为零，合力没有方向，磁电力比也未定义。","Both forces vanish. Neither direction nor ratio is defined."):
  f.fz?t("偏角是合力与法线轴所成的较小角，范围为 0° 到 90°。磁力的 z 分量始终为零。","Tilt is the smaller angle from the normal axis. The magnetic z component is always zero."):
  t("此时电力为零，磁力沿切面。合力与法线的夹角为 90°。","The electric force vanishes. The magnetic force lies in the plane, 90° from the normal."));
 const params=new URLSearchParams({preset:"normal",q,alpha,phi,ez});
 if(en)params.set("lang","en");
 $("apply").href="../?"+params+"#calculator";$("report").href=reportURL();
 viewPlanes();presentEvidence();
}
$("polar").oninput=event=>{alpha=+event.target.value;calculate()};
$("phi").onchange=event=>{phi=+event.target.value;calculate()};
$("ez").onchange=event=>{ez=+event.target.value;calculate()};
for(const b of document.querySelectorAll("[data-charge]"))b.onclick=()=>{q=+b.dataset.charge;calculate()};
$("sweep").onclick=()=>{
 const lines=["charge_e,incidence,alpha_deg,phi_deg,speed_m_s,Ez_V_m,FBx_N,FBy_N,FBz_N,FB_N,FEz_N,ratio,tilt_deg,matlab_line,wolfram_line,calculated_at"];
 for(let n=0;n<=180;n++){
   const f=electrode(n,phi,q,100,ez),r=exact[archiveKey(n)];
   lines.push([q,1,n,phi,100,ez,f.fx,f.fy,0,f.magnitude,f.fz,f.fz?f.magnitude/Math.abs(f.fz):f.magnitude?"Inf":"NaN",f.angle??"",r?.matlab[0]??"",r?.wolfram[0]??"",c.repo+"/tree/gh-pages/guide"].join(","));
 }
 const a=document.createElement("a");a.download="lorentz-q"+q+"-phi"+phi+"-Ez"+ez+".csv";
 a.href=URL.createObjectURL(new Blob([lines.join("\r\n")+"\r\n"],{type:"text/csv;charset=utf-8"}));a.click();
 setTimeout(()=>URL.revokeObjectURL(a.href),3000);
};
function diagrams(){
 for(const b of document.querySelectorAll("[data-figure]"))toggle(b,+b.dataset.figure===figure);
 const folder=en?"en":"zh-en",key=figure?"07-ion-drift":"06-free-trajectories";
 $("diagram").src=$("enlarge").href="../figures/"+folder+"/"+key+".png";
 $("diagram").alt=figure?t("图 4 · 水溶液中的离子漂移","Figure 4 · Ion drift in water"):t("图 3 · 无碰撞带电粒子轨迹","Figure 3 · Collisionless trajectories");
 msg("fig-name",$("diagram").alt);
 msg("fig-heading",figure?t("看角度，别把放大图当成位移","Read the angle, not the magnified displacement"):t("无碰撞时，磁力改变速度方向","A magnetic force bends a free trajectory"));
 msg("fig-body",figure?t("在模型设定的水溶液中，切向 1 T 磁场对应的 Na⁺ 漂移偏角仅约 2.97 × 10⁻⁶°，Cl⁻ 约为 4.53 × 10⁻⁶°。实测还需掌握局部电场和碰撞条件。","For the modeled aqueous solution and tangential 1 T field, the drift tilts are about 2.97 × 10⁻⁶° for Na⁺ and 4.53 × 10⁻⁶° for Cl⁻. Actual motion also depends on local fields and collisions."):
 t("切向 1 T 磁场中，1 eV 自由电子的回旋半径约 3.37 μm。磁力与瞬时速度垂直，单独作用时不改变速率。切换到离子漂移，比较适用条件。","A free 1 eV electron in the tangential 1 T field follows a circle of radius about 3.37 μm. The magnetic force is perpendicular to velocity and does no work. Switch to ion drift to compare assumptions."));
 link($("read-fig"),reportURL()+"#"+key,t("定位报告原图 ↗","Find in report ↗"));
 $("pdf").href="../report-"+folder+".pdf";
}
for(const b of document.querySelectorAll("[data-figure]"))b.onclick=()=>{figure=+b.dataset.figure;diagrams()};
function product(){calculate();diagrams()}

function render(){
 document.documentElement.lang=en?"en":"zh-CN";
 document.documentElement.dataset.theme=dark?"dark":"light";
 document.title=c.name+" · "+pair(c.title);
 const nav=navText[en?"en":"zh"];
 msg("language",nav.switch);msg("theme",dark?nav.light:nav.theme);
 toggle($("theme"),dark);
 msg("runtime",c.runtime);
 msg("heading",pair(c.heading)); msg("introSearch",pair(c.search));
 $("lookup").placeholder=pair(c.placeholder);
 msg("source-title",pair(c.sourceTitle));msg("source",pair(c.source));
 msg("limits",pair(c.limits));msg("rights",pair(c.rights));
 link($("docs"),c.docs[Number(en)],t("使用手册 ↗","User guide ↗"));
 link($("maintain"),c.maintain,t("维护说明 ↗","Maintenance ↗"));
 $("assets").replaceChildren();
 for(const [name,url] of c.assets)link(add($("assets"),"a",name),url,name);
 for(const el of document.querySelectorAll("[data-label]")){
   el.setAttribute("aria-label",pair(el.dataset.label.split("|")));
 }
 if(typeof product==="function")product();
 find(false);
 document.body.dataset.ready="true";
}
let notification;
async function take(text){
 try{
   await navigator.clipboard.writeText(text);
   msg("notice",t("已复制","Copied"));
   $("notice").hidden=false;
   clearTimeout(notification);
   notification=setTimeout(()=>$("notice").hidden=true,2400);
 }catch{
   const manual=add(document.body,"dialog","","manual");
   const field=add(manual,"textarea",text);
   field.value=text;
   const done=add(manual,"button",t("完成","Done"));
   done.onclick=()=>manual.close();
   manual.onclose=()=>manual.remove();
   manual.showModal();field.focus();field.select();
 }
}
function chooseTask(id,scroll=true){
 $("lookup").value=id;find(true);sync();
 if(scroll)$("find").scrollIntoView();
}
for(const button of document.querySelectorAll("[data-task]"))button.onclick=()=>chooseTask(button.dataset.task);
for(const button of document.querySelectorAll("[data-prompt]"))button.onclick=()=>{
 const x=all.find(a=>a.id===button.dataset.prompt);
 if(!x)return;
 const command=c.drill?"node cli.mjs show "+x.id:x.command;
 const prev=mode;mode="question";
 const text=prompt(x,command);mode=prev;
 take(text);
};
$("lookup").oninput=()=>{find(true);sync()};
$("copy").onclick=()=>take($("example").textContent);
$("prompt-copy").onclick=()=>take($("prompt").textContent);
$("language").onclick=()=>{en=!en;render();sync()};
$("theme").onclick=()=>{dark=!dark;render();sync()};
render();
