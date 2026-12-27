const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:3});
await p.goto('file://'+path.join(__dirname,'poster.html'));await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.join(__dirname,'poster-a4.pdf'),preferCSSPageSize:true,printBackground:true});
await p.screenshot({path:path.join(__dirname,'poster-a4.png'),clip:{x:0,y:0,width:793,height:1122}});await b.close()})()
