// Renders a built preview page to MP4, frame by frame, in headless Chrome.
// Needs Node 18+, ffmpeg, and Chrome or Chromium.
//   npm i puppeteer-core
//   CHROME=/path/to/chrome node render.mjs index.html [--scale 2]
// Extra Chrome flags (for example in a container): CHROME_ARGS="--no-sandbox"
// --scale 2 renders 3840x2160 (4K); the default is 1920x1080.
// Output: demo-<width>p.mp4 (H.264, 30 fps, no audio) and a poster JPEG.
import puppeteer from 'puppeteer-core';
import {spawn} from 'node:child_process';
import path from 'node:path';

const args = process.argv.slice(2);
const file = path.resolve(args.find(a => a.endsWith('.html')) || 'index.html');
const scale = Number(args[args.indexOf('--scale') + 1]) || 1;
const FPS = 30;

const browser = await puppeteer.launch({executablePath: process.env.CHROME, headless: true, args: ['--disable-gpu', ...(process.env.CHROME_ARGS || '').split(' ').filter(Boolean)]});
const page = await browser.newPage();
await page.setViewport({width: 1920, height: 1080, deviceScaleFactor: scale});
await page.goto('file://' + file + '?render', {waitUntil: 'networkidle0'}); // ?render = bare 1920x1080 frame
await page.evaluate(() => document.fonts.ready);
const D = await page.evaluate(() => window.__tl.D);

const out = `demo-${1080 * scale}p.mp4`;
const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
  '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p',
  '-movflags', '+faststart', out], {stdio: ['pipe', 'inherit', 'inherit']});
const frame = await page.$('#frame');
for (let i = 0; i <= Math.round(D * FPS); i++) {
  await page.evaluate(t => window.__tl.seek(t), i / FPS);  // the timeline is a pure function of time
  ff.stdin.write(await frame.screenshot({type: 'png'}));
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
await page.evaluate(t => window.__tl.seek(t), 3);
await frame.screenshot({path: 'poster.jpg', type: 'jpeg', quality: 85});
await browser.close();
console.log('wrote', out);
