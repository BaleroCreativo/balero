const {chromium}=require('playwright');
const fs=require('fs');
(async()=>{
  const b=await chromium.launch({args:['--allow-file-access-from-files','--no-sandbox']});
  for(const nm of process.argv.slice(2)){
    const pg=await b.newPage({viewport:{width:1080,height:1440}});
    await pg.goto('file://'+process.cwd()+'/'+nm+'.html');
    await pg.waitForTimeout(700);
    fs.mkdirSync(nm,{recursive:true});
    const els=await pg.$$('.s');
    for(let i=0;i<els.length;i++) await els[i].screenshot({path:nm+'/slide-'+(i+1)+'.png'});
    console.log(nm,els.length);
  }
  await b.close();
})();
