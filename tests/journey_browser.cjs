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
  await page.locator("#summaryClose").click();
  await page.locator("#recorded").click();
  assert.match(await page.locator("#recordedStage").innerText(),/Class vote/);
  assert(await page.locator("#report").isDisabled());
  await page.locator("#present").click();
  for(const [width,height] of [[1366,768],[1920,1080]]){
    await page.setViewportSize({width,height});
    const stage=await page.locator("#recordedStage").boundingBox();
    assert(stage&&stage.height>height*.48,"Presentation stage must remain large");
  }
  await page.locator("#forward").click();
  assert.equal(await page.locator("#recordedStage .caseAnswer").count(),2);
  assert(await page.locator("#report").isDisabled());
  await page.locator("#forward").click();
  await page.getByRole("button",{name:"Scan these comments · live NLP"}).click();
  assert.match(await page.locator("#recordedStage").innerText(),/Scanner unavailable/);
  assert.match(await page.locator("#recordedStage").innerText(),/No live results have been substituted/);
  await page.getByRole("button",{name:"Back to the class vote"}).click();
  assert.match(await page.locator("#recordedStage").innerText(),/Class vote/);
  for(let i=0;i<4;i++)await page.locator("#forward").click();
  assert.match(await page.locator("#recordedStage").innerText(),/Counterexample/);
  assert.equal(await page.locator("#recordedStage .casePath .caseDecision").count(),6);
  assert(await page.locator("#report").isEnabled());
  await page.locator("#report").click();
  assert.match(await page.locator("#summaryBody").innerText(),/hybrid not run/);
  assert.equal(await page.locator("#summaryBody .armGuide").count(),0);
  assert.deepEqual(errors,[]);
  await page.screenshot({path:"journey-browser.png"});
  if(process.env.TEST_LIVE_LEDGER==="1"){
    await page.goto("http://127.0.0.1:8765/journey");
    await page.locator("#recorded").click();
    await page.locator("#forward").click();
    await page.locator("#forward").click();
    await page.getByRole("button",{name:"Scan these comments · live NLP"}).click();
    await page.waitForFunction(()=>document.querySelector(".xrayMetrics")?.textContent.includes("1 distinct wordings"));
    assert.match(await page.locator(".xrayMetrics").innerText(),/3 exact copies grouped/);
    await page.getByRole("button",{name:"Try two wording variants"}).click();
    await page.waitForFunction(()=>document.querySelector(".xrayMetrics")?.textContent.includes("3 distinct wordings"));
    assert.match(await page.locator(".xrayExplain").innerText(),/Similar wording/);
    const health=await (await page.request.get("http://127.0.0.1:8765/health")).json();
    assert.equal(health.model_loaded,false,"CPU scan must not load Qwen");
    assert.deepEqual(errors,[]);
    await page.screenshot({path:"journey-xray.png"});
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
