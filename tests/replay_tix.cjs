// Optional browser checks against a loopback Hugo server. No requests leave the machine.
const assert = require("node:assert/strict");
const { chromium } = require("playwright");
const expected = require("./fixtures/tix/expect.output.json");
const truth = require("./fixtures/tix/ground_truth.core.json");
const baseURL = process.argv[2] || "http://127.0.0.1:4188";
const signup = "https://buttondown.com/api/emails/embed-subscribe/olshansky";
assert.equal(new URL(baseURL).hostname, "127.0.0.1");

function replay(kind, adapter) {
  const fixture = require(`./fixtures/tix/replay.${kind}.fixture.json`);
  assert.equal(fixture.schemaVersion, 1);
  assert.equal(fixture.caseId, expected.caseId);
  assert.equal(fixture.kind, kind);
  assert.equal(fixture.adapter, adapter);
  assert.ok(fixture.inputs.length && fixture.inputs.every(e => Number.isInteger(e.ms) && e.ms >= 0));
  return fixture.inputs.slice().sort((a, b) => a.ms - b.ms);
}

async function check(page) {
  const active = page.locator(".tix-pins [aria-current]");
  const email = page.getByLabel("Email address");
  const actions = {
    home: () => page.goto("/"),
    "profile-tix": () => page.locator('.buttons [title="TIX (Blog)"]').click(),
    "filter-blogs": () => page.locator('.tix-pins [href="/tags/tib/"]').press("Enter"),
    "open-article": () => page.locator(`[aria-label="Read ${truth.title}"]`).click(),
    "scroll-end": async () => {
      assert.equal(new URL(page.url()).pathname, expected.path);
      await email.scrollIntoViewIfNeeded();
      assert.deepEqual(await page.locator(".post-tags a").allTextContents(), expected.tags.map(tag => "#" + tag));
    },
    back: async () => {
      await page.goBack();
      assert.match(await active.innerText(), /^TIB/);
    },
  };
  for (const { action } of replay("computer-use", "browser-actions")) {
    assert.ok(Object.hasOwn(actions, action));
    await actions[action]();
  }

  const scenes = {home: "/", TIX: "/tix/", TIB: "/tags/tib/", footer: expected.path};
  for (const { scene, width, height } of replay("screen", "browser-snapshot")) {
    assert.ok(Object.hasOwn(scenes, scene) && Number.isInteger(width) && Number.isInteger(height));
    await page.setViewportSize({ width, height });
    await page.goto(scenes[scene]);
    if (scene === "footer") {
      await email.scrollIntoViewIfNeeded();
      const article = await page.locator(".writing-page").boundingBox();
      const nav = await page.locator(".writing-nav").boundingBox();
      assert.ok(nav.y > article.y + article.height);
    } else {
      if (scene !== "home") assert.equal(await active.locator("b").innerText(), scene);
      const form = await page.locator(".buttondown-signup").first().boundingBox();
      assert.ok(form.y >= 0 && form.y + form.height <= height, scene);
    }
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    if (process.env.TIX_SCREENSHOTS) {
      await page.screenshot({ animations: "disabled", path: `${process.env.TIX_SCREENSHOTS}/${scene}-${width}.png` });
    }
  }

  await page.goto(expected.path);
  let total = 0;
  let status;
  const sent = [];
  await page.context().route(signup, async route => {
    const request = route.request();
    sent.push([request.method(), request.postData()]);
    await route.fulfill({status, contentType: "text/plain", body: "Offline test"});
  });
  for (const step of replay("network", "offline-submit")) {
    status = step.stubStatus;
    assert.ok([undefined, 503, 200].includes(status) && typeof step.email === "string");
    await email.fill(step.email);
    const popup = status && page.context().waitForEvent("page");
    await page.getByRole("button", {name: "Subscribe"}).click();
    if (popup) {
      const result = await popup;
      await result.waitForLoadState();
      await result.close();
      assert.deepEqual(sent[total++], ["POST", "email=reader%40example.com&embed=1"]);
    } else {
      assert.equal(await email.evaluate(input => input.checkValidity()), false);
    }
    assert.equal(sent.length, step.expectedRequests);
  }

  const missing = await page.goto(expected.path.replace("/tix/", "/posts/"));
  assert.equal(missing.status(), expected.oldPathStatus);
}

async function main() {
  const browser = await chromium.launch({channel: "chrome"});
  try {
    const context = await browser.newContext({baseURL, serviceWorkers: "block"});
    const page = await context.newPage();
    page.setDefaultTimeout(5000);
    const errors = [];
    page.on("pageerror", error => errors.push(error.message));
    await context.route("**/*", route =>
      new URL(route.request().url()).origin === new URL(baseURL).origin ? route.continue() : route.abort());
    await check(page);
    assert.deepEqual(errors, []);
    console.log("Passed TIX navigation, layouts and intercepted signup requests.");
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
