const {chromium}=require('playwright');
(async()=>{const [,,src,out,w,h]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w||1400,height:+h||470}});
await p.goto('file://'+src);await p.waitForTimeout(300);await p.screenshot({path:out,fullPage:true});await b.close();})();
