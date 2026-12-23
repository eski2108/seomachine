const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});
  const urls = [['brentford','https://www.k1removals.com/areas-covered/brentford-removals/'],['intl','https://www.k1removals.com/areas-covered/international-removals/'],['dubai','https://www.k1removals.com/blog/moving-to-dubai-from-the-uk/']];
  for (const [w,h,tag] of [[1366,900,'1366'],[390,844,'390']]) {
    const ctx = await b.newContext({viewport:{width:w,height:h}, userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'});
    const p = await ctx.newPage();
    for (const [n,u] of urls) {
      let ok=false;
      for (let i=0;i<4 && !ok;i++){
        await p.goto(u+'?v='+Date.now(),{waitUntil:'domcontentloaded',timeout:60000}).catch(e=>console.log('goto err',e.message));
        try { await p.waitForSelector('#main-content',{timeout:20000}); ok=true;} catch(e){ console.log(n,tag,'retry',i, await p.title()); await p.waitForTimeout(6000);}
      }
      await p.waitForTimeout(2500);
      await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}window.scrollTo(0,0);});
      await p.waitForTimeout(1500);
      const info = await p.evaluate(()=>({t:document.title,h1:[...document.querySelectorAll('h1')].map(x=>x.innerText),d:(document.querySelector('meta[name=description]')||{}).content,c:(document.querySelector('link[rel=canonical]')||{}).href,ld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.innerText.includes('FAQPage')).filter(Boolean).length,len:document.body.innerText.length}));
      console.log(n,tag,JSON.stringify(info));
      await p.screenshot({path:`/home/claude/seomachine/k1tools/shots/${n}-${tag}.png`,fullPage:true});
      if(n!=='brentford'){ require('fs').writeFileSync(`/home/claude/seomachine/k1tools/shots/${n}.txt`, await p.evaluate(()=>document.body.innerText)); }
    }
    await ctx.close();
  }
  await b.close();
})();
