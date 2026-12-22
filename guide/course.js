window.COURSE = {
  "name": "Electrode · 1 T",
  "home": "https://yuxuan6426.github.io/electrode-lorentz-1t/",
  "repo": "https://github.com/yuxuan6426/electrode-lorentz-1t",
  "runtime": "Python 3.9+",
  "first": "force",
  "drill": false,
  "docs": [
    "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/docs/agent.md",
    "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/docs/agent.en.md"
  ],
  "maintain": "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/AGENTS.md",
  "title": [
    "把磁力方向算清楚",
    "Find the direction of the force"
  ],
  "kicker": [
    "电极与溶液   /   磁场方向",
    "Electrode interface   /   Field orientation"
  ],
  "lead": [
    "让一价粒子沿电极法线运动。转动 1 T 磁场，再切换电荷符号，观察哪个力分量变号。",
    "Move a singly charged particle along the electrode normal. Rotate a 1 T field and reverse the charge to see which force component changes sign."
  ],
  "heading": [
    "从矢量图回到计算表",
    "Trace each vector to the tables"
  ],
  "search": [
    "按分量、屏蔽长度、运动尺度或计算引擎查找。",
    "Search by component, screening length, motion scale or engine."
  ],
  "placeholder": [
    "例如 法线、德拜、MATLAB",
    "Try normal, Debye or MATLAB"
  ],
  "sourceTitle": [
    "区分瞬时力和迁移速度",
    "Distinguish force from drift"
  ],
  "source": [
    "计算器以电极法线为 z 轴，磁场极角为 α，方位角为 φ。电荷 q、速度和磁场的方向共同确定磁力方向。数据对应两套计算引擎的归档输出。",
    "The calculator uses z as the electrode normal, α as the field’s polar angle and φ as its azimuth. Charge and velocity set the sign of the magnetic force. Two archived numerical models supply the data."
  ],
  "rights": [
    "请注明报告、图号、源码版本与原始数据表。仓库未附独立许可，转载图件或分发改编材料前请确认授权。",
    "Cite the report, figure, code version and data file. The repository supplies no standalone license. Check permission before redistributing figures or adaptations."
  ],
  "limits": [
    "这里只讨论指定参数下的模型。碰撞、扩散和局域电场会影响离子运动，不能把瞬时磁力直接当作溶液中的稳定漂移。",
    "These predictions apply to the stated model. Collisions, diffusion and local fields affect ion motion. An instantaneous force alone cannot predict steady drift in solution."
  ],
  "assets": [
    [
      "agent.json",
      "../agent.json"
    ],
    [
      "llms.txt",
      "../llms.txt"
    ],
    [
      "llms-full.txt",
      "../llms-full.txt"
    ],
    [
      "AGENTS.md",
      "https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/AGENTS.md"
    ]
  ],
  "guard": [
    "先只读核对，保留原表和单位。区分复算结果、归档记录与实测数据。",
    "Keep original tables and units intact. Distinguish recomputations, archived outputs and measurements."
  ]
};
// q v x B, v = 100 m/s along +z, azimuth = 0. All display units are SI.
function demo(el,c,t,pair,add){
 el.replaceChildren();
 let sign=Number(el.dataset.sign||1);
 add(el,"div","B = 1 T · v = +100 m/s · φ = 0°","caption");
 add(el,"h3",t("磁场转过 90°，磁力怎样变？","How does a 90° turn change the force?"));
 const box=add(el,"div","","scene");
 const svg=document.createElementNS("http://www.w3.org/2000/svg","svg");
 svg.setAttribute("viewBox","0 0 320 138");svg.setAttribute("aria-hidden","true");box.append(svg);
 function mark(tag,attrs,label){
   const m=document.createElementNS(svg.namespaceURI,tag);
   for(const [k,v] of Object.entries(attrs))m.setAttribute(k,v);
   if(label)m.textContent=label;
   svg.append(m);return m;
 }
 for(const [x,y,label] of [[14,136,"0°"],[147,136,"90°"],[267,136,"180°"],[5,19,"+1"],[5,68," 0"],[5,117,"−1"]]){
   mark("text",{x,y,fill:"currentColor"},label);
 }
 mark("path",{d:"M30 12V114M30 63H292M161 10V116",stroke:"currentColor","stroke-width":1,"stroke-dasharray":"4 4"});
 const curve=mark("path",{fill:"none",stroke:"var(--mark)","stroke-width":2.6});
 const point=mark("circle",{fill:"var(--mark)",stroke:"currentColor",r:5});
 const label=add(el,"label","");label.htmlFor="theta";
 const f=add(el,"input","");f.id="theta";f.type="range";f.min=0;f.max=180;f.value=el.dataset.alpha||"90";
 const g=add(el,"div","","methods");
 const choices=[1,-1].map(q=>{
   const b=add(g,"button",q>0?"+e":"−e");
   b.onclick=()=>{sign=q;draw()};return b;
 });
 const result=add(el,"output","","reading");result.setAttribute("aria-live","polite");
 add(el,"p",t("纵轴是磁力 y 分量与最大磁力大小之比。把电荷换号，方向反转。此处只画瞬时磁力。","The vertical axis shows the y component divided by the maximum force magnitude. Reversing charge reverses the direction. This is an instantaneous force."));
 const link=add(el,"a",t("对照受力表 ↓","Check the force table ↓"),"plain");
 link.href="#find";
 link.onclick=()=>{const q=document.getElementById("lookup");q.value="force";q.dispatchEvent(new Event("input"))};
 function draw(){
   const angle=Number(f.value);
   el.dataset.alpha=angle;el.dataset.sign=sign;
   label.textContent=t("极角","Polar angle")+" α = "+angle+"°";
   choices.forEach((b,i)=>b.setAttribute("aria-pressed",String(sign===(i?-1:1))));
   const ratio=a=>a%180===0?0:sign*Math.sin(Math.PI*a/180);
   const x=a=>30+a*262/180;
   const y=a=>63-49*ratio(a);
   curve.setAttribute("d",Array.from({length:181},(_,i)=>(i?"L":"M")+x(i).toFixed(2)+" "+y(i).toFixed(2)).join(""));
   point.setAttribute("cx",x(angle));point.setAttribute("cy",y(angle));
   const fy=1.602176634e-17*ratio(angle);
   result.textContent="Fy = "+(fy===0?"0":fy.toExponential(4))+" N";
 }
 f.oninput=draw;draw();
}
