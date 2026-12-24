// Convierte cada README.md en PDF. Usa el Chrome instalado.
// Uso: npm install && node generar_pdf.mjs            (todos)
//      node generar_pdf.mjs tema-1             (uno)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import katex from 'katex';
import { marked } from 'marked';
import { chromium } from 'playwright-core';

const aqui = path.dirname(fileURLToPath(import.meta.url));
const modulo = (r) => pathToFileURL(path.join(aqui, 'node_modules', r)).href;

export function aHtml(archivo, { tema = 'light', abierto = false, extra = '' } = {}) {
  let md = fs.readFileSync(archivo, 'utf8').replace(/\r\n/g, '\n');
  const formulas = [];
  const guardar = (tex, displayMode) => {
    // Más aire entre filas cuando la matriz tiene fracciones.
    tex = tex.replace(/\\begin\{([bv]matrix)\}(.*?)\\end\{\1\}/g, (m) => (m.includes('\\frac') ? m.replace(/ \\\\ /g, ' \\\\[5pt] ') : m));
    formulas.push(katex.renderToString(tex, { displayMode, throwOnError: true, strict: 'ignore' }));
    return `@@F${formulas.length - 1}@@`;
  };
  md = md.replace(/\$`([^`]+)`\$/g, (_, t) => guardar(t, false));
  let html = marked.parse(md).replace(/@@F(\d+)@@/g, (_, i) => formulas[+i]);
  if (abierto) html = html.replace(/<details>/g, '<details open>');
  const base = pathToFileURL(path.dirname(path.resolve(archivo)) + path.sep).href;
  return `<!doctype html><html lang="es"><head><meta charset="utf-8"><base href="${base}">
<link rel="stylesheet" href="${modulo(`github-markdown-css/github-markdown-${tema}.css`)}">
<link rel="stylesheet" href="${modulo('katex/dist/katex.min.css')}">
<style>body{margin:0;background:${tema === 'dark' ? '#0d1117' : '#fff'}}${extra}</style></head>
<body><article class="markdown-body">${html}</article></body></html>`;
}

async function pdf(navegador, ruta) {
  const carpeta = path.join(aqui, '..', ruta);
  const nombre = path.basename(ruta);
  const temporal = path.join(carpeta, '.temporal.html');
  const extra = `.markdown-body{font-size:11.5px} summary{list-style:none;color:#1d4ed8;margin-bottom:6px} summary::marker{content:''}
    li,tr,blockquote,img{break-inside:avoid} table:not(:has(tr:nth-child(12))){break-inside:avoid}
    details>:last-child,article>:last-child{margin-bottom:0 !important}
    h2,h3,h4,h3+p,summary,.paso,p:has(+ p > img),p:has(+ table),p:has(+ .paso){break-after:avoid} p{break-inside:avoid}
    .markdown-body img{display:block;margin:6px 0;max-height:30mm} .markdown-body img[alt^="Diagrama"]{width:auto;max-height:46mm} .markdown-body td,.markdown-body th{padding:3px 9px}
    .markdown-body .katex{font-size:1.08em} .markdown-body p{margin-bottom:9px} .markdown-body hr{height:1px;margin:16px 0}`;
  const aviso = '<p><em>Matemática para Informática 1 · UNAHUR.</em></p>';
  let html = aHtml(path.join(carpeta, 'README.md'), { abierto: true, extra });
  const titulo = html.match(/<h1>(.*?)<\/h1>/)[1];
  html = html.replace(/<p><a href="[./]*README\.md">[\s\S]*?<\/p>/, '')
    .replace(' Intentá resolver cada ejercicio antes de abrir la solución.', '')
    .replaceAll('Ver solución', 'Solución')
    .replaceAll('href="../', 'href="https://github.com/javierpereyra-ciencias/matematica-para-informatica-unahur/blob/main/')
    .replace(/<p>(F[₁-₉] (?:(?!<\/p>)[\s\S])*:<\/p>)/g, '<p class="paso">$1')
    .replace('</h1>', `</h1>${aviso}`)
    .replace('</head>', `<title>Matemática para Informática 1 · ${titulo}</title></head>`);
  fs.writeFileSync(temporal, html);
  const p = await navegador.newPage();
  try {
    await p.goto(pathToFileURL(temporal).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({
      path: path.join(carpeta, `${nombre}.pdf`), format: 'A4', printBackground: true,
      margin: { top: '16mm', bottom: '16mm', left: '17mm', right: '17mm' }, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#666"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    });
  } finally {
    await p.close();
    fs.unlinkSync(temporal);
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const raiz = path.join(aqui, '..');
  const todos = fs.readdirSync(raiz).filter((d) => /^tema-\d+$/.test(d));
  const pedidos = process.argv.length > 2 ? process.argv.slice(2) : todos;
  const navegador = await chromium.launch({ channel: 'chrome' });
  try {
    for (let i = 0; i < pedidos.length; i += 4) await Promise.all(pedidos.slice(i, i + 4).map((r) => pdf(navegador, r)));
  } finally { await navegador.close(); }
  console.log(`PDF listos: ${pedidos.length}`);
}
