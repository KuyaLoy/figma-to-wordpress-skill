// A local fixture site with planted faults, for tests/fixture.test.mjs: http://127.0.0.1:<port>/
import http from 'node:http';
import zlib from 'node:zlib';

const CRC = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
const crc32 = (buf) => {
  let c = 0xffffffff;
  for (const b of buf) c = CRC[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
};
const chunk = (type, data) => {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length);
  const td = Buffer.concat([Buffer.from(type), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(td));
  return Buffer.concat([len, td, crc]);
};
// A solid-colour RGB PNG of w x h.
export function png(w, h, [r, g, b]) {
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(w, 0);
  ihdr.writeUInt32BE(h, 4);
  ihdr[8] = 8; ihdr[9] = 2; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;
  const row = Buffer.alloc(1 + w * 3);
  for (let x = 0; x < w; x++) { row[1 + x * 3] = r; row[2 + x * 3] = g; row[3 + x * 3] = b; }
  const raw = Buffer.concat(Array.from({ length: h }, () => row));
  return Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]), chunk('IHDR', ihdr),
    chunk('IDAT', zlib.deflateSync(raw)), chunk('IEND', Buffer.alloc(0))]);
}

export const PAGE = `<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Fixture</title><meta name="description" content="A fixture page"><link rel="canonical" href="/">
<style>body{margin:0;font-family:Arial,sans-serif} h1{margin:0;font-size:32px;line-height:40px}</style></head><body>
<section data-section="hero" style="height:300px">
  <h1>Fixture</h1>
  <img alt="srcset" srcset="/img-800.png 800w, /img-1600.png 1600w" sizes="400px" width="400" height="50"
    style="display:block;width:400px;height:50px">
</section>
<section data-section="soft"><img alt="soft" src="/img-400.png" style="display:block;width:400px;height:50px"></section>
<section data-section="wide"><div class="too-wide" style="width:2000px;height:10px"></div></section>
<section data-section="clip"><p class="cut" style="height:20px;overflow:hidden;width:200px;margin:0">
  Long text that cannot fit in a box twenty pixels high, so the rest of it is cut off by its own box.</p></section>
<section data-section="tap"><p>Read <a href="#a">this inline link</a> in a sentence.</p>
  <a class="tiny" href="#x" style="display:inline-block;width:10px;height:10px"></a></section>
<section data-section="photo" style="height:200px;background-image:url(/img-light.png);background-size:cover">
  <p class="low" style="color:#eeeeee;font-size:16px;margin:0;padding:40px">Low contrast text over a light image</p>
</section>
<script>console.error('planted console error');</script>
</body></html>`;

// The same page after a change (for baseline.mjs): the hero heading is bigger; and a page with no sections.
export const CHANGED = PAGE.replace('font-size:32px;line-height:40px', 'font-size:40px;line-height:48px');
const PLAIN = '<!doctype html><html lang="en"><head><title>Plain</title></head><body><p>No sections</p></body></html>';

const FILES = {
  '/img-400.png': () => png(400, 50, [200, 60, 40]),
  '/img-800.png': () => png(800, 100, [200, 60, 40]),
  '/img-1600.png': () => png(1600, 200, [200, 60, 40]),
  '/img-light.png': () => png(200, 100, [250, 250, 250]),
};

export function start() {
  const cache = {};
  const server = http.createServer((req, res) => {
    const p = new URL(req.url, 'http://x').pathname;
    if (p === '/' || p === '/index.html') {
      res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
      return res.end(PAGE);
    }
    if (p === '/changed' || p === '/plain') {
      res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
      return res.end(p === '/changed' ? CHANGED : PLAIN);
    }
    if (FILES[p]) {
      res.writeHead(200, { 'content-type': 'image/png', 'cache-control': 'max-age=3600' });
      return res.end((cache[p] ||= FILES[p]()));
    }
    res.writeHead(404, { 'content-type': 'text/plain' });
    return res.end('not found');
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve({
    base: `http://127.0.0.1:${server.address().port}`, close: () => new Promise((r) => server.close(r)),
  })));
}
