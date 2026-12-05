// Screenshot each specimen page with Firefox (Playwright borrowed read-only from the HMS checkout).
// Usage: node tools/shoot.mjs   → writes tools/shots/<page>.png (not part of the publishable output)
import { createRequire } from "node:module";
import { mkdirSync, readdirSync } from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const require = createRequire("/home/hatch/workspace/hms-main/repo/package.json");
const { firefox } = require("playwright");
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const out = path.join(root, "tools", "shots");
mkdirSync(out, { recursive: true });

const browser = await firefox.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
for (const name of readdirSync(path.join(root, "specimens")).filter((n) => n.endsWith(".html"))) {
  await page.goto(pathToFileURL(path.join(root, "specimens", name)).href);
  await page.evaluate(() => document.fonts.ready);
  const failed = await page.evaluate(() => [...document.fonts].filter((f) => f.status === "error").map((f) => f.family));
  await page.screenshot({ path: path.join(out, name.replace(".html", ".png")), fullPage: true });
  console.log(name, "font load errors:", failed.length ? failed.join(", ") : "none");
}
await browser.close();
