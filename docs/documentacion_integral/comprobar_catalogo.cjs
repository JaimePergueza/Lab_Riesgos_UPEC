const {chromium}=require('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1030-493-0_26.1030.493.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/playwright');
const path=require('path');
const {pathToFileURL}=require('url');
(async()=>{
  const browser=await chromium.launch({channel:'chrome',headless:true,args:['--disable-gpu','--disable-software-rasterizer']});
  try{
    const page=await browser.newPage({viewport:{width:1440,height:1100}});
    const errors=[];page.on('pageerror',e=>errors.push(String(e)));page.on('crash',()=>console.log('PAGE_CRASH'));
    await page.goto(pathToFileURL(path.join(__dirname,'entrega/Catalogo_tecnico_UPEC.html')).href);
    console.log('OPEN',page.url(),await page.title(),'COUNTS',await page.locator('#resCount').count(),'ERRORS',errors);
    await page.locator('#type').selectOption('StaticMesh');
    console.log('FILTER',page.url(),'COUNT',await page.locator('#resCount').count());
    if(!((await page.locator('#resCount').textContent()).includes('547')))throw Error('Conteo de modelos');
    console.log('VISIBILITY',await page.evaluate(()=>({hidden:document.querySelector('#resources').hidden,style:getComputedStyle(document.querySelector('#resources')).display,input:getComputedStyle(document.querySelector('#search')).display})));
    await page.evaluate(()=>{const e=document.querySelector('#search');e.value='Autoclave';e.dispatchEvent(new Event('input',{bubbles:true}));document.querySelector('#resTable tbody tr').click();});
    if(!(await page.locator('#assetDetail').textContent()).includes('StaticMesh'))throw Error('Ficha de modelo');
    await page.evaluate(()=>{document.querySelector('[data-tab=blueprints]').click();const e=document.querySelector('#bpSearch');e.value='BP_FirstPersonCharacter';e.dispatchEvent(new Event('input',{bubbles:true}));const g=document.querySelector('#graphSelect');g.value='EventGraph';g.dispatchEvent(new Event('change',{bubbles:true}));});
    if(!(await page.locator('#graphDetail').textContent()).includes('1340 nodos'))throw Error('Grafo personaje');
    await page.evaluate(()=>{document.querySelector('[data-tab=actors]').click();const e=document.querySelector('#actorSearch');e.value='EPP_Bata';e.dispatchEvent(new Event('input',{bubbles:true}));document.querySelector('#actorTable tbody tr').click();});
    if(!(await page.locator('#actorDetail').textContent()).includes('IndiceOrden'))throw Error('Propiedades de instancia');
    await page.evaluate(()=>{document.querySelector('[data-tab=flows]').click();const e=document.querySelector('#flowSelect');e.value='arquitectura';e.dispatchEvent(new Event('change',{bubbles:true}));});
    await page.locator('#flow').waitFor();
    await page.waitForFunction(()=>document.querySelector('#flow').complete&&document.querySelector('#flow').naturalWidth>0);
    await page.screenshot({path:path.join(__dirname,'qa/catalogo.png'),fullPage:true,timeout:15000});
    if(errors.length)throw Error(errors.join('\n'));
    console.log('CATALOG_OK modelos filtro ficha grafo instancias y diagrama');
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
