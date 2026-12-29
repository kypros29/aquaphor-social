// screenshots of prepared HTML files. usage: node shot.js jobs.json
const { chromium } = require("playwright");
const { pathToFileURL } = require("url");
(async () => {
  const jobs = JSON.parse(require("fs").readFileSync(process.argv[2], "utf8"));
  const b = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  for (const j of jobs) {
    const p = await b.newPage({ viewport: { width: j.w, height: j.h } });
    await p.goto(pathToFileURL(j.html).href, { waitUntil: "networkidle" });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    const inter = await p.evaluate(() => [...document.fonts].some(f => f.family.includes("Inter") && f.status === "loaded"));
    if (!inter) throw new Error("Inter font did not load: " + j.html);
    const o = { path: j.out, type: j.png ? "png" : "jpeg", omitBackground: !!j.clear }; if (!j.png) o.quality = 90;
    await p.screenshot(o); await p.close(); console.log("ok", j.out.split(/[\\/]/).pop());
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
