// Original 80 x 80 scene. Each logical pixel maps to 3 x 3 TFT pixels.
function draw(ctx,t=0,mode='Home',hearts=3,minutes=14*60+32){
 let ink='#606977',shade='#414855',cream='#fbf4d8',sun='#ffad44',red='#e86546',wood='#c68a5e',sage='#588364',white='#fffcde',dark=mode==='Sleep',bounce=mode==='Play'?Math.round(Math.abs(Math.sin(t/230))*6):0
 const box=(x,y,w,h,c)=>{ctx.fillStyle=c;ctx.fillRect(x,y,w,h)}
 const map=(x,y,p,c)=>p.forEach((s,j)=>[...s].forEach((a,i)=>{if(c[a])box(x+i,y+j,1,1,c[a])}))
 const heart=(x,y,c)=>map(x,y,['.xx.xx.','xxxxxxx','xxxxxxx','.xxxxx.','..xxx..','...x...'],{x:c})
 let d=['111101101101111','010110010010111','111001111100111','111001111001111','101101111001001','111100111001111','111100111101111','111001010010010','111101111101111','111101111001111','000010000010000']
 function time(n){return ('0'+Math.floor(n/60)).slice(-2)+':'+('0'+n%60).slice(-2)}
 box(0,0,80,80,dark?'#676582':cream)
 for(let i=0;i<3;i++)heart(5+i*9,5,i<hearts?red:'#dcc2a7')
 ;[...time(minutes)].forEach((digit,i)=>[...d[digit===':'?10:+digit]].forEach((p,k)=>{if(+p)box(56+i*4+k%3,5+Math.floor(k/3),1,1,dark?white:shade)}))
 box(0,54,80,3,wood);box(0,55,80,1,'#e1ae79');box(0,57,80,23,dark?'#997374':'#d6ce9d')
 for (let [x,y,w] of [[1,62,11],[69,61,11],[24,77,13],[58,74,7],[5,73,4]]) box(x,y,w,1,'#db9d68')
 ctx.save();ctx.translate(-4,-2);box(7,18,23,23,wood);box(9,20,19,19,dark?'#313451':'#95d4d8')
 box(11,23,6,6,dark?'#ffe9ac':sun);box(12,22,4,8,dark?'#ffe9ac':sun)
 if(dark)box(10,22,5,6,'#313451')
 box(20,27,8,2,white);box(23,25,4,3,white);box(9,35,19,4,sage);box(9,33,5,3,sage);box(23,32,5,5,sage)
 box(18,20,1,19,wood);box(9,30,19,1,wood);box(5,41,27,2,'#ac704d')
 ctx.restore();ctx.save();ctx.translate(2,0);box(68,39,1,13,sage)
 map(61,32,['.......ggg....','......gggg....','......ggg.....','......gg......','.......g...GGG','.......g..GGGG','.......g.GGGGG','gggg...g.GGGG.','ggggg..gGGG...','.ggggg.gG.....','...ggggg......','......gg......'],{g:sage,G:'#85a556'})
 box(62,48,13,3,'#b9553a');box(63,51,11,7,red);box(65,51,2,5,'#fa9163')
 ctx.restore();for(let [x,y,w,h] of [[16,61,48,11],[11,63,58,7],[8,65,64,3]])box(x,y,w,h,'#7da78d')
 for(let [x,y,w,h] of [[16,60,48,11],[11,62,58,7],[8,64,64,3]])box(x,y,w,h,'#c4e6a3')
 box(24,64,34,2,'#88b699')
 let u= Math.floor(t/700)%2, y=32-bounce+(dark?6:u)
 // curled tail
 box(47,60-bounce,10,4,ink);box(54,58-bounce,5,4,ink);box(57,55-bounce,4,5,ink);box(58,51-bounce,4,6,ink);box(56-u,51-bounce,5+u,4,ink)
 box(30,49-bounce,19,15,ink);box(28,55-bounce,23,8,ink)
 for(let x of [30,42]){box(x,62-bounce,7,3,ink);box(x,61-bounce,6,1,shade)}
 box(38,60-bounce,2,4,shade);box(30,51-bounce,19,2,red);box(38,52-bounce,3,3,sun)
 // Rounded British Shorthair cheeks, wide pupils and compact ears.
 const fur='#858e9b',lit='#acb3bc',nose='#514047'
 for(let [x,w] of [[30,6],[43,6]]) box(x,62-bounce,w,2,fur)
 for(let row=0;row<8;row++){
  box(26,y+row,3+row,1,ink);box(50-row,y+row,3+row,1,ink)
 }
 for(let x of [28,48])box(x,y+3,3,3,'#c39693')
 for(let [x,yy,w,h] of [[31,3,17,17],[27,5,25,14],[24,8,31,9],[23,11,33,4],[29,19,21,2],[33,21,13,1]])box(x,y+yy,w,h,ink)
 for(let [x,yy,w,h] of [[32,4,15,2],[28,6,23,11],[26,9,27,8],[25,12,29,3],[30,17,19,2],[34,19,11,1]])box(x,y+yy,w,h,fur)
 box(38,y+5,3,2,ink);box(33,y+6,2,1,ink);box(44,y+6,2,1,ink)
 let blink=dark||t%3800>3630
 for(let x of [29,44]){
   if(blink){box(x,y+12,6,1,shade);box(x+1,y+13,4,1,shade)}
   else{
    map(x,y+9,['.oooo.','oyyyyo','oykkyo','oykkyo','oyyyyo','.oooo.'],{o:'#d67614',y:'#ffcc32',k:'#202430'})
    box(x+2+(mode==='Play'?1:0),y+10,2,4,'#202430');box(x+1,y+10,1,1,'#fffada')
   }
 }
 box(34,y+15,11,3,lit);box(36,y+18,7,1,lit)
 box(38,y+14,3,1,nose);box(39,y+15,1,2,nose);box(37,y+17,2,1,nose);box(40,y+17,2,1,nose)
 for(let x of [21,52]){box(x,y+14,6,1,shade);box(x,y+17,6,1,shade)}
 if(mode==='Pet')heart(36,20-u*2,red)
 if(dark)map(53,24,['xxxxx','...x.','..x..','.x...','xxxxx'],{x:white})
 if(mode==='Play'){let x=10+Math.round(6*Math.sin(t/500));box(x,59-bounce,7,7,red);box(x,62-bounce,7,1,white)}
 if(mode==='Feed'){box(12,60,10,3,'#92543a');box(10,62,14,2,'#427e83');box(12,64,10,3,'#6fa8a8')}
}
