const assert = require("node:assert/strict");
const {chromium} = require("playwright");

async function test() {
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH});
  try {
    const page = await browser.newPage({viewport: {width: 390, height: 844}});
    page.setDefaultTimeout(8000);
    const errors = [];
    page.on("pageerror", error => errors.push(error.message));
    const responses = [];
    page.on("response", response => {
      if (response.url().endsWith("/api/v1/recommend")) responses.push(response);
      if (response.status() >= 500) errors.push(response.url());
    });
    await page.goto(process.argv[2], {waitUntil: "domcontentloaded"});
    await page.click("#compare-brands summary");
    await page.click("#compare-all");
    const count = await page.locator("#brand option").count();
    assert(count > 1);
    assert.equal(await page.locator("[name=compare_brand]:checked").count(), count - 1);
    const submit = page.locator("#recommend-form [type=submit]");
    await submit.click();
    const rows = page.locator("#comparison-results button");
    await rows.first().waitFor();
    assert.equal(await rows.count(), count);
    assert.equal(new Set(await rows.locator("strong").allTextContents()).size, count);
    assert.match(await page.innerText("#comparison-results"), /%/);
    await rows.nth(1).click();
    await page.click('[data-language="en"]');
    assert.equal(await rows.nth(1).getAttribute("aria-pressed"), "true");
    assert.equal(await page.innerText("#result-title"), "Size comparison");
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    const rowFor = name => rows.filter({has: page.getByText(name, {exact: true})});
    assert.match(await rowFor("Warrix").innerText(), /L · .*WA-243FBATH53/s);
    assert.match(await rowFor("Nanyang").innerText(), /No verified size chart/);
    await page.click("#compare-clear");
    await submit.click();
    await page.waitForSelector("#result-content .empty", {state: "detached"});
    assert.equal(await rows.count(), 0);
    await page.click('[data-i18n="sizingModeKnown"]');
    await page.selectOption("#known-brand", {label: "Uniqlo"});
    await page.selectOption("#known-size", {label: "M"});
    await page.click("#compare-all");
    await submit.click();
    await rows.first().waitFor();
    assert.match(await rows.filter({hasText: "Nike"}).innerText(), /S ·/);
    assert.equal(responses.length, count * 2 + 1);
    await page.click('[data-i18n="sizingModeMeasure"]');
    await page.click('[data-category="shoes"]');
    assert.equal(await rows.count(), 0, "Clothing results remain in shoes tab");
    await submit.click();
    await rows.first().waitFor();
    assert.equal(await rows.count(), count);
    assert.match(await page.innerText("#comparison-results"), /%/);
    for (const response of responses.slice(-count)) {
      const payload = response.request().postDataJSON();
      assert.equal(payload.category, "shoes");
      assert.deepEqual(payload.measurements, {foot_length: 25});
    }
    assert.equal(responses.length, count * 3 + 1);
    assert.match(await rowFor("Nanyang").innerText(), /M · 100%.*KHYA/s);
    assert.match(await rowFor("Warrix").innerText(), /No verified size chart/);
    assert.match(await rowFor("GU").innerText(), /High Top Sneakers/);
    assert.match(await rowFor("MUJI").innerText(), /US 7 · 100%/);
    assert.match(await rowFor("Gap").innerText(), /Gap 7.*Gap 8/s);
    await page.selectOption("#gender", "women");
    await submit.click();
    await rows.first().waitFor();
    assert.equal(await rows.count(), count);
    assert.match(await rowFor("GU").innerText(), /Oxford Shoes/);
    assert.match(await rowFor("MUJI").innerText(), /US 8 · 100%/);
    assert.match(await rowFor("Gap").innerText(), /Gap 8 · 100%/);
    assert.equal(responses.length, count * 4 + 1);
    const missing = responses.filter(response => !response.ok());
    assert.equal(missing.length, 4);
    for (const response of missing) {
      assert.equal(response.status(), 404);
      assert.equal((await response.json()).detail, "Verified chart not found");
    }
    console.log(responses.length - missing.length, "successful recommendations,", missing.length, "expected missing charts");
    await page.evaluate(() => {
      document.querySelector("#recommend-form").requestSubmit();
      document.querySelector('[data-category="clothing"]').click();
    });
    await page.waitForSelector("#recommend-form [type=submit]:enabled");
    assert.equal(await rows.count(), 0);
    await page.fill("#height", "300");
    await page.click('[data-category="shoes"]');
    assert(await page.locator("#height").isDisabled());
    await submit.click();
    await rows.first().waitFor();
    assert.equal(await rows.count(), count);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}
test().catch(error => {console.error(error); process.exitCode = 1;});
