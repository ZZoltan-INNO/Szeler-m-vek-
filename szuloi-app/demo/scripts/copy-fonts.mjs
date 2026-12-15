// A betűtípusokat (Fraunces, Figtree; OFL licenc) helyben szolgáljuk ki, nem a Google Fonts-ról,
// hogy az app ne küldjön IP-címet harmadik félnek, és offline is működjön.
import { readFileSync, writeFileSync, copyFileSync, mkdirSync } from 'node:fs';
const out = 'www/fonts';
mkdirSync(out, { recursive: true });
const sets = { fraunces: [500, 600], figtree: [400, 500, 700] };
let css = '/* Generálva: scripts/copy-fonts.mjs */\n';
for (const [fam, weights] of Object.entries(sets)) {
  for (const w of weights) {
    const src = readFileSync(`node_modules/@fontsource/${fam}/${w}.css`, 'utf8');
    for (const block of src.split('/*').slice(1)) {
      const head = block.split('*/')[0].trim();
      if (!/^[\w-]+-(latin|latin-ext)-\d+-normal$/.test(head)) continue;
      let body = block.slice(block.indexOf('*/') + 2);
      body = body.replace(/,\s*url\([^)]*\.woff\)\s*format\('woff'\)/g, '');
      for (const m of body.matchAll(/url\(\.\/files\/([^)]+\.woff2)\)/g)) copyFileSync(`node_modules/@fontsource/${fam}/files/${m[1]}`, `${out}/${m[1]}`);
      css += body.replaceAll('./files/', './').trim() + '\n';
    }
  }
}
writeFileSync(`${out}/fonts.css`, css);
console.log('fonts ok');
