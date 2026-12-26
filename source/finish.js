/* metal finishes, painted once per colour and used on the page and in 3D */
const PAT={waves:'Brushed',sun:'Satin',hills:'Carbon',blocks:'Fluted',rings:'Spun'},FIN={},hex=c=>/^#[0-9a-f]{6}$/i.test(c)?c:'#1c1d21';
function finish(col,pat){const k=col+pat;if(FIN[k])return FIN[k];const w=1280,h=808,c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),I=x.createImageData(w,h),d=I.data,b=rgb(hex(col));let s=7;const R=()=>(s=s*16807%2147483647)/2147483647,row=Array.from({length:h},()=>R()),ph=Array.from({length:h},()=>R()*6.28);
  for(let j=0;j<h;j++){let r=R();for(let i=0;i<w;i++){let m=1;const u=i/w,v=j/h;
    if(pat==='hills'){const a=(i>>4)+(j>>4)&1,q=a?(i&15)/16:(j&15)/16;m=.62+.5*Math.sin(q*3.14)*(a?1:.7)}
    else if(pat==='blocks'){const q=(i%44)/44;m=.62+.62*Math.sin(q*3.14)**1.5}
    else if(pat==='rings'){const X=i-w*.76,Y=j-h*.32,a=Math.atan2(Y,X),q=Math.hypot(X,Y);m=.86+.34*Math.cos(a*2-.7)**4+.12*(row[Math.floor(q)%h]-.5)}
    else if(pat==='sun')m=.94+.05*(R()-.5);
    else{r=r*.95+R()*.05;m=.9+.24*(row[j]-.5)+.7*(r-.5)+.03*Math.sin(u*5+ph[j])}
    m*=.8+.42*Math.exp(-(((u+v*.55-.62)/.3)**2));const o=(j*w+i)*4;for(let n=0;n<3;n++)d[o+n]=Math.min(255,b[n]*m+(m>1?(m-1)*70:0));d[o+3]=255}}
  x.putImageData(I,0,0);return FIN[k]={c,u:c.toDataURL('image/jpeg',.9)}}
