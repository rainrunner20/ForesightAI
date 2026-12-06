const assert=require("node:assert/strict"),{chromium}=require("playwright"),path=require("node:path"),{pathToFileURL}=require("node:url");
(async()=>{
 const browser=await chromium.launch({headless:true});
 try{
  const page=await browser.newPage({viewport:{width:1600,height:900},reducedMotion:"no-preference"});
  const errors=[];page.on("pageerror",e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.resolve("demo_lab/journey.html")).href);
  await page.locator("#stepMode").check();
  await page.locator("#historyCase").click();
  await page.waitForFunction(()=>document.querySelector("#position").textContent.startsWith("1 /"));
  await page.waitForFunction(()=>document.querySelector("#play").textContent==="Play");
  const station=await page.locator("#cinemaLayers .cinemaStation").first().elementHandle();
  await page.locator("#forward").click();
  await page.waitForFunction(()=>document.querySelector("#position").textContent.startsWith("2 /"));
  const packet=page.locator(".cinemaPacket").first();
  await packet.waitFor({state:"attached"});
  const start=await packet.evaluate(n=>getComputedStyle(n).transform);
  await page.waitForTimeout(350);
  const end=await packet.evaluate(n=>getComputedStyle(n).transform);
  assert.notEqual(start,end,"Packet must visibly move over time");
  assert(await station.evaluate(n=>n.isConnected),"Station must persist through the next event");
  await page.waitForTimeout(1500);
  assert.equal(await page.locator(".cinemaPacket").count(),0,"Flight completes and removes packet");
  await page.locator("#traceToggle").click();
  assert(await page.locator(".timelineitems").isVisible());
  await page.locator(".beat").last().click();
  assert.match(await page.locator("#cinemaHeading").innerText(),/takeaway/i);
  await page.locator("#report").click();
  assert.match(await page.locator("#inspector").innerText(),/documented|faulty/i);
  assert.deepEqual(errors,[]);
  await page.screenshot({path:"journey-browser.png"});
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
