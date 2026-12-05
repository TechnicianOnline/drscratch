// Build print HTML from src/ templates (inlines logo, QR, shared head), then render PDFs/PNGs with headless Edge.
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const D=__dirname,S=path.join(D,'src');
const r=f=>fs.readFileSync(f,'utf8');
const logo=r(path.join(D,'..','site','assets','logo.svg'));
const qr=r(path.join(D,'qr.svg'));
const head=r(path.join(S,'_head.html')),cardCss=r(path.join(S,'_card.css'));
const front=r(path.join(S,'_card-front.html')),back=r(path.join(S,'_card-back.html'));
const tab='<div class="tab"><b>(951) 933-6030</b><span>Dr. Scratchy · scratches &amp; bumpers</span></div>';
const fill=s=>s.replace('<!--HEAD-->',head).replace('<!--CARD_CSS-->',cardCss)
 .replace('<!--CARD_FRONT_X10-->',front.repeat(10)).replace('<!--CARD_BACK_X10-->',back.repeat(10))
 .replace('<!--CARD_FRONT-->',front).replace('<!--CARD_BACK-->',back).replace('<!--TABS-->',tab.repeat(9))
 .split('<!--LOGO-->').join(logo).split('<!--QR-->').join(qr);
const EDGE='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const jobs={'business-card':[336,384],'business-card-bleed':[360,432],'business-cards-sheet':[816,2112],'brochure':[1056,1632],'rate-card':[816,1056],'flyer':[816,1056]};
fs.mkdirSync(path.join(D,'preview'),{recursive:true});
for(const [n,[w,h]] of Object.entries(jobs)){
 const out=path.join(D,n+'.html');fs.writeFileSync(out,fill(r(path.join(S,n+'.html'))));
 const url='file:///'+out.split(path.sep).join('/');
 const prof=path.join(process.env.TEMP,'edge-print-'+n+'-'+Date.now());
 const run=a=>{for(let i=0;i<2;i++){try{execFileSync(EDGE,a,{stdio:'ignore',timeout:90000});return}catch(e){console.log(n,'retry',e.code||e.signal)}}throw new Error(n+' render failed')};
 const common=['--headless=new','--disable-gpu','--no-first-run','--virtual-time-budget=8000','--user-data-dir='+prof];
 run([...common,'--no-pdf-header-footer','--print-to-pdf='+path.join(D,n+'.pdf'),url]);
 run([...common,'--hide-scrollbars','--force-device-scale-factor=2','--window-size='+w+','+h,'--screenshot='+path.join(D,'preview',n+'.png'),url]);
 console.log(n,fs.statSync(path.join(D,n+'.pdf')).size,'bytes pdf');
}
fs.copyFileSync(path.join(D,'preview','rate-card.png'),path.join(D,'rate-card.png'));
