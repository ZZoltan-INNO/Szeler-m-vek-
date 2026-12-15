// A claude.ai-n közzétehető webes változat (iPhone-os kipróbáláshoz): ugyanaz az app,
// a betűk a Google Fonts-ról, ikon és manifest nélkül (a közzétételi keret ezeket nem használja).
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const src = readFileSync('www/index.html', 'utf8');
const head = src.match(/<style>[\s\S]*<\/style>/)[0];
const body = src.match(/<body>([\s\S]*)<\/body>/)[1];
const out = `<title>Babszem szülői app demó</title>
<meta name="claude:search" content="Kitalált adatokkal kipróbálható bölcsődei szülői app: a nevelő rögzíti a gyerekek érkezését, evését, alvását és hangulatát, a szülő telefonon látja a gyereke napját és üzenhet, a vezető a jelenlétet látja. Napló app, óvodai app, kindergarten app demó.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Figtree:wght@400;500;700&display=swap" rel="stylesheet">
${head}
${body}`;
mkdirSync('dist-web', { recursive: true });
writeFileSync('dist-web/babszem-demo.html', out);
console.log('dist-web/babszem-demo.html');
