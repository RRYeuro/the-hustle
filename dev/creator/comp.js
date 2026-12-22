const IM={},FILES=window.CR_FILES;let ready=null;
const load=()=>ready=ready||Promise.all(Object.keys(FILES).map(k=>new Promise((d,x)=>{const i=new Image();i.onload=()=>{IM[k]=i;d()};i.onerror=()=>x(k);i.src=FILES[k]}))).then(()=>1);
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const PC={},PK=[],PL=[];
/* one piece, recolored. kinds: skin, hair, cloth */
function piece(sh,i,kind,col,lo){const CELL=lo?288:576,k=[sh,i,kind,col,lo?1:0].join();if(PC[k])return PC[k];const c=mk(CELL,CELL),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IM[sh],(i%4)*576,Math.floor(i/4)*576,576,576,0,0,CELL,CELL);
  if(kind){const D=x.getImageData(0,0,CELL,CELL),d=D.data,T=hx(col);const B=[196,133,98];for(let p=0;p<d.length;p+=4){if(!d[p+3])continue;const r=d[p],g=d[p+1],b=d[p+2],l=(r+g+b)/765;
    if(kind==='skin'){const s=(Math.max(r,g,b)-Math.min(r,g,b))/255,w=Math.min(1,Math.max(0,(s-.07)/.12))*Math.min(1,l/.16);for(let j=0;j<3;j++){const v=d[p+j],q=T[j]/B[j];d[p+j]=v+w*(Math.min(255,q>1?255-(255-v)*(255-T[j])/(255-B[j]):v*q)-v)}}
    else if(kind==='hair'){const t=Math.min(1,l/.42);for(let j=0;j<3;j++){const dk=T[j]*.22,lt=Math.min(255,T[j]*1.25+18);d[p+j]=t<.16?d[p+j]*.8:dk+(lt-dk)*Math.pow((t-.16)/.84,.8)}}
    else{const q=p>>2,X=(q%CELL)*288/CELL,cen=Math.abs(X-144);if(sh==='top'&&((i===5&&(X<70||X>211||(l>.9&&cen<36)))||(i===8&&l>.86&&cen<30&&b-r<8)||(i===11&&l>.9&&cen<26)))continue;const t=l/.79;for(let j=0;j<3;j++)d[p+j]=t<=1?T[j]*t+(1-t)*8:T[j]+(255-T[j])*(t-1)*1.6}}x.putImageData(D,0,0)}
  if(sh==='face'){x.globalCompositeOperation='destination-out';const u=CELL/288;x.fillRect(0,227*u,(144-53)*u,70*u);x.fillRect((144+53)*u,227*u,120*u,70*u)}const Q=lo?PL:PK;PC[k]=c;Q.push(k);if(Q.length>(lo?150:26))delete PC[Q.shift()];return c}
