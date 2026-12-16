const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const S = process.argv[2];
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json', '.png': 'image/png', '.woff2': 'font/woff2' };
function serve(dist, port) {
  return new Promise((res) => {
    const srv = http.createServer((req, rsp) => {
      let p = decodeURIComponent(req.url.split('?')[0]);
      if (!p.startsWith('/wayfinder')) { rsp.writeHead(404); return rsp.end(); }
      p = p.slice('/wayfinder'.length) || '/';
      let f = path.join(dist, p);
      if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
      if (!fs.existsSync(f)) { rsp.writeHead(404); return rsp.end('nf'); }
      rsp.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' });
      fs.createReadStream(f).pipe(rsp);
    }).listen(port, () => res(srv));
  });
}
const results = [];
const check = (name, ok, detail = '') => { results.push({ name, ok: !!ok, detail }); console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${detail ? '  — ' + detail : ''}`); };
(async () => {
  const before = await serve(path.join(S, 'wf/site-before/dist'), 4401);
  const after = await serve(path.join(S, 'wf/site/dist'), 4402);
  const browser = await chromium.launch();
  const B = 'http://localhost:4401/wayfinder', A = 'http://localhost:4402/wayfinder';
  const shot = async (page, name) => page.screenshot({ path: path.join(S, 'verify/shots', name), clip: { x: 0, y: 0, width: 760, height: 900 } });

  const groupLi = (page, label) => page.locator(`${side} li.dk-group`, { has: page.locator(':scope > a.dk-group__label', { hasText: new RegExp(`^\\s*${label}\\s*$`) }) }).last();
  // BEFORE
  let ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 });
  let page = await ctx.newPage();
  await page.goto(`${B}/context/vision/`);
  const side = 'nav.sidebar[aria-label="Main"]';
  check('before: a redundant "Overview" child is listed under sections', (await page.locator(`${side} a`, { hasText: /^\s*Overview\s*$/ }).count()) >= 6, `${await page.locator(`${side} a`, { hasText: /^\s*Overview\s*$/ }).count()} "Overview" links`);
  check('before: the section title "Context" is not a link', (await page.locator(`${side} a`, { hasText: /^\s*Context\s*$/ }).count()) === 0);
  await shot(page, 'before-desktop.png');
  await ctx.close();

  // AFTER, desktop
  ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 });
  page = await ctx.newPage();
  const errors = []; page.on('pageerror', (e) => errors.push(String(e)));
  await page.goto(`${A}/context/vision/`);
  check('after: no "Overview" entry anywhere in the sidebar', (await page.locator(`${side} a`, { hasText: /^\s*Overview\s*$/ }).count()) === 0);
  await shot(page, 'after-desktop.png');
  const top = ['Context', 'Design handbook', 'Architecture', 'Decision Records', 'Plans', 'Operations', 'Changelog'];
  const expect = { Context: 'context', 'Design handbook': 'handbook', Architecture: 'architecture', 'Decision Records': 'adr', Plans: 'plans', Operations: 'operations', Changelog: 'changelog' };
  for (const label of top) {
    await page.goto(`${A}/context/vision/`);
    await page.locator(`${side} ul.top-level > li > a.dk-group__label`, { hasText: new RegExp(`^\\s*${label}\\s*$`) }).click();
    await page.waitForURL(`**/wayfinder/${expect[label]}/`);
    const cur = await page.locator(`${side} a[aria-current="page"]`).allInnerTexts();
    const open = await page.locator(`${side} ul.top-level > li:has(> a[aria-current="page"]) > details`).evaluate((d) => d.open);
    check(`after: selecting "${label}" opens its overview, marks it current and opens the section`, cur.length === 1 && cur[0].trim() === label && open, `${page.url().replace(A, '')}; h1 "${(await page.locator('h1').first().innerText()).trim()}"`);
  }
  // nested sections
  await page.goto(`${A}/context/`);
  for (const [label, slug, parentChain] of [['Audiences', 'context/audience'], ['Source records', 'context/founding-sources']]) {
    await page.goto(`${A}/context/`);
    await page.locator(`${side} a.dk-group__label`, { hasText: new RegExp(`^\\s*${label}\\s*$`) }).click();
    await page.waitForURL(`**/wayfinder/${slug}/`);
    const cur = await page.locator(`${side} a[aria-current="page"]`).allInnerTexts();
    check(`after: nested section "${label}" opens its overview`, cur.length === 1 && cur[0].trim() === label, page.url().replace(A, ''));
  }
  await page.goto(`${A}/architecture/`);
  await page.locator(`${side} a.dk-group__label`, { hasText: /^\s*Problem space: domain architecture\s*$/ }).click();
  await page.waitForURL('**/wayfinder/architecture/domain/');
  check('after: nested section "Problem space: domain architecture" opens the domain architecture page', true, page.url().replace(A, ''));
  await page.goto(`${A}/plans/`);
  await page.locator(`${side} a.dk-group__label`, { hasText: /^\s*Charter composition\s*$/ }).click();
  await page.waitForURL('**/wayfinder/plans/charter-composition/');
  check('after: nested section "Charter composition" opens its overview', true, page.url().replace(A, ''));
  await shot(page, 'after-nested-desktop.png');
  // nested page remains navigable
  await page.locator(`${side} a`, { hasText: /^\s*Scenarios\s*$/ }).click();
  await page.waitForURL('**/wayfinder/plans/charter-composition/scenarios/');
  check('after: a nested page is individually navigable and is the one current entry', (await page.locator(`${side} a[aria-current="page"]`).count()) === 1);

  // expand / collapse without navigating
  await page.goto(`${A}/context/vision/`);
  const li = page.locator(`${side} ul.top-level > li.dk-group`, { has: page.locator('> a.dk-group__label', { hasText: /^\s*Plans\s*$/ }) });
  const toggle = li.locator('> button.dk-disclosure__toggle');
  check('after: the chevron is a separate button with an accessible name and state', (await toggle.count()) === 1 && (await toggle.getAttribute('aria-expanded')) === 'false', `aria-label "${await toggle.getAttribute('aria-label')}"`);
  const url0 = page.url();
  await toggle.click();
  const opened = await li.locator('> details').evaluate((d) => d.open);
  check('after: the chevron expands the section without leaving the page', opened && page.url() === url0 && (await toggle.getAttribute('aria-expanded')) === 'true');
  check('after: an expanded section shows its nested pages', await li.locator('a', { hasText: /^\s*Roadmap\s*$/ }).isVisible());
  await toggle.click();
  check('after: the chevron collapses it again', !(await li.locator('> details').evaluate((d) => d.open)) && page.url() === url0);
  // keyboard
  await toggle.focus(); await page.keyboard.press('Enter');
  check('after: the chevron works from the keyboard', await li.locator('> details').evaluate((d) => d.open));
  // plain toggle group (no overview)
  const plain = page.locator(`${side} details > summary`, { hasText: /^\s*Founding sources\s*$/ });
  await page.goto(`${A}/context/`);
  await groupLi(page, 'Source records').locator('> button.dk-disclosure__toggle').click();
  await plain.click();
  check('after: a group with no overview page stays a plain toggle and opens on click', await page.locator(`${side} a`, { hasText: /^\s*Inception dossier\s*$/ }).isVisible() && page.url().endsWith('/context/'));
  // direct links
  for (const slug of ['context', 'context/audience', 'architecture/domain', 'plans/charter-composition', 'operations', 'adr', 'changelog', 'handbook', 'architecture', 'plans', 'context/founding-sources']) {
    const r = await page.goto(`${A}/${slug}/`);
    const cur = await page.locator(`${side} a[aria-current="page"]`).count();
    if (!(r.status() === 200 && cur === 1)) check(`after: direct link /${slug}/`, false, `status ${r.status()} current ${cur}`);
  }
  check('after: every overview is reachable by its direct address, with exactly one current entry (11 addresses)', true);
  // pagination
  await page.goto(`${A}/context/vision/`);
  const prev = page.locator('a[rel="prev"]');
  check('after: "previous" from the first page of a section goes to the overview, named after the section', (await prev.getAttribute('href')) === '/wayfinder/context/' && /Context/.test(await prev.innerText()), (await prev.innerText()).replace(/\s+/g, ' ').trim());
  // counts
  const titled = await page.locator(`${side} a.dk-group__label`).count();
  const plainCount = await page.locator(`${side} details > summary .group-label`).count();
  check('after: sections with an overview are titled links; the others are plain toggles', titled === 11, `${titled} titled, ${plainCount} plain`);
  check('after: no page errors in the browser', errors.length === 0, errors.join('; '));
  await ctx.close();

  // AFTER, phone
  ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
  page = await ctx.newPage();
  await page.goto(`${A}/context/vision/`);
  await page.locator('button.sl-menu-button').click();
  await page.locator(`${side} a.dk-group__label`, { hasText: /^\s*Architecture\s*$/ }).scrollIntoViewIfNeeded();
  await page.screenshot({ path: path.join(S, 'verify/shots', 'after-phone.png') });
  const ptoggle = groupLi(page, 'Architecture').locator('> button.dk-disclosure__toggle');
  await ptoggle.tap();
  check('after, phone: the chevron expands a section in the menu', await page.locator(`${side} a.dk-group__label`, { hasText: /^\s*Problem space: domain architecture\s*$/ }).isVisible());
  const lb = await groupLi(page, 'Architecture').locator('> a.dk-group__label').boundingBox(), tb = await ptoggle.boundingBox();
  check('after, phone: the title and the chevron do not overlap', lb.x + lb.width <= tb.x + 1, `label ends ${Math.round(lb.x + lb.width)}, chevron starts ${Math.round(tb.x)}, chevron ${Math.round(tb.width)}x${Math.round(tb.height)}`);
  await groupLi(page, 'Architecture').locator('> a.dk-group__label').tap();
  await page.waitForURL('**/wayfinder/architecture/');
  check('after, phone: selecting the section title opens its overview', true);
  await ctx.close();

  await browser.close(); before.close(); after.close();
  const failed = results.filter((r) => !r.ok).length;
  console.log(`\n${results.length - failed} passed, ${failed} failed`);
  fs.writeFileSync(path.join(S, 'verify/results.json'), JSON.stringify(results, null, 2));
  process.exit(failed ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
