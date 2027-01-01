#!/usr/bin/env node
// @ts-check
/*
 * The navigation coverage check.
 *
 * It compares the sidebar the BUILT site shows with the pages the built site
 * publishes. It reads the rendered sidebar from the HTML in dist/, so groups
 * generated from a folder are checked as they came out, not as they were
 * configured. Run it after `pnpm run build`:
 *
 *   node scripts/check-navigation.mjs dist --base /wayfinder --site https://open-kitty.github.io
 *
 * What it verifies:
 *   - every published page is in the sidebar exactly once, or is in the one
 *     list of deliberate exclusions (`excludedFromNavigation` in
 *     src/navigation.mjs), and never both;
 *   - every exclusion still names a published page;
 *   - no internal entry points to a page that does not exist;
 *   - a group generated from a folder has entries, and only pages of that folder;
 *   - an external link is recognised as external and is not counted as a page;
 *   - the top-level groups are the published sections of
 *     docs/_meta/sections.yaml, same labels, same order, and each holds only
 *     pages of its own section;
 *   - every page shows the same sidebar, marks itself as the current entry
 *     once, and has the groups that contain it open;
 *   - no "previous" or "next" link at the foot of a page leaves the site.
 *
 * Other modes:
 *   --self-test    run the checks against small made-up sites, and fail unless
 *                  each kind of fault is detected;
 *   --print-tree   also print the rendered sidebar as an indented tree;
 *   --tree-only    print the tree and check nothing (works on any Starlight build).
 *
 * Exit status: 0 the navigation is consistent; 1 at least one fault; 2 the
 * check could not run (no build, bad arguments, unreadable configuration).
 */
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const TOOL = 'check-navigation';
const SITE_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

// ---------------------------------------------------------------------------
// Reading the rendered sidebar
// ---------------------------------------------------------------------------

/** Decode the few character references Astro writes into text and attributes. */
function decodeEntities(text) {
  return text
    .replace(/&#x([0-9a-f]+);/gi, (_, hex) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#(\d+);/g, (_, dec) => String.fromCodePoint(parseInt(dec, 10)))
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&nbsp;/g, ' ')
    .replace(/&amp;/g, '&');
}

/** Read one attribute from the inside of a start tag. Null when absent; '' for a bare attribute. */
function attribute(tagSource, name) {
  const match = new RegExp(`(?:^|\\s)${name}(?:\\s*=\\s*(?:"([^"]*)"|'([^']*)'|([^\\s>]+)))?(?=\\s|$)`, 'i').exec(tagSource);
  if (!match) return null;
  return decodeEntities(match[1] ?? match[2] ?? match[3] ?? '');
}

/**
 * @typedef {{ type: 'link', label: string, href: string, current: boolean }} RenderedLink
 * @typedef {{ type: 'group', label: string, open: boolean, entries: RenderedEntry[] }} RenderedGroup
 * @typedef {RenderedLink | RenderedGroup} RenderedEntry
 */

/**
 * Parse the main sidebar out of one built page. Starlight renders a group as
 * `<details><summary>label</summary><ul>…</ul></details>` and a page or
 * external link as `<a href>`. Returns null when the page has no sidebar.
 *
 * A group whose label is the link to its overview page (the toolkit's
 * title-as-index rendering, doc-kitty ADR-0075 and ADR-0091) comes out as
 * `<a class="dk-group__label" href>label</a><details><summary/><ul>…</ul></details>`.
 * It is read as the same group: the label is the group's label, and the link
 * is the group's first entry, so the overview page is counted once, in its
 * group, whichever way the build rendered it.
 *
 * @param {string} html
 * @returns {RenderedEntry[] | null}
 */
export function parseSidebar(html) {
  const start = /<nav\b[^>]*\bclass="[^"]*\bsidebar\b[^"]*"[^>]*>/i.exec(html);
  if (!start) return null;
  const from = start.index + start[0].length;
  const end = html.indexOf('</nav>', from);
  if (end === -1) return null;
  const source = html
    .slice(from, end)
    .replace(/<script\b[\s\S]*?<\/script>/gi, '')
    .replace(/<style\b[\s\S]*?<\/style>/gi, '')
    .replace(/<svg\b[\s\S]*?<\/svg>/gi, '')
    .replace(/<!--[\s\S]*?-->/g, '');

  /** @type {RenderedGroup} */
  const root = { type: 'group', label: '', open: true, entries: [] };
  const stack = [root];
  /** @type {RenderedLink | null} */
  let link = null;
  let inSummary = false;
  const tag = /<(\/?)([a-zA-Z][\w-]*)((?:"[^"]*"|'[^']*'|[^>"'])*)>/g;
  let last = 0;
  let match;
  const text = (/** @type {string} */ raw) => {
    const value = decodeEntities(raw).replace(/\s+/g, ' ');
    if (link) link.label += value;
    else if (inSummary && !(/** @type {any} */ (stack[stack.length - 1]).titled)) stack[stack.length - 1].label += value;
  };
  while ((match = tag.exec(source))) {
    text(source.slice(last, match.index));
    last = tag.lastIndex;
    const closing = match[1] === '/';
    const name = match[2].toLowerCase();
    if (name === 'details') {
      if (!closing) {
        /** @type {RenderedGroup & { titled?: boolean }} */
        const group = { type: 'group', label: '', open: attribute(match[3], 'open') !== null, entries: [] };
        const siblings = stack[stack.length - 1].entries;
        const before = /** @type {(RenderedEntry & { groupLabel?: boolean }) | undefined} */ (siblings[siblings.length - 1]);
        if (before?.type === 'link' && before.groupLabel) {
          siblings.pop();
          delete before.groupLabel;
          group.label = before.label;
          group.titled = true;
          group.entries.push(before);
        }
        stack.push(group);
      } else if (stack.length > 1) {
        const group = /** @type {RenderedGroup} */ (stack.pop());
        group.label = group.label.trim();
        stack[stack.length - 1].entries.push(group);
      }
    } else if (name === 'li' && closing) {
      // A titled group with no children has no <details>: its label stays a plain link.
      const siblings = stack[stack.length - 1].entries;
      const last = /** @type {(RenderedEntry & { groupLabel?: boolean }) | undefined} */ (siblings[siblings.length - 1]);
      if (last?.type === 'link' && last.groupLabel) delete last.groupLabel;
    } else if (name === 'summary') {
      inSummary = !closing;
    } else if (name === 'a') {
      if (!closing) {
        link = { type: 'link', label: '', href: attribute(match[3], 'href') ?? '', current: attribute(match[3], 'aria-current') === 'page' };
        if (/(?:^|\s)dk-group__label(?:\s|$)/.test(attribute(match[3], 'class') ?? '')) /** @type {any} */ (link).groupLabel = true;
      } else if (link) {
        link.label = link.label.trim();
        stack[stack.length - 1].entries.push(link);
        link = null;
      }
    }
  }
  return root.entries;
}

/** Every link of a rendered tree, in order, with the labels of the groups above it. */
function flatten(entries, trail = []) {
  /** @type {{ link: RenderedLink, trail: string[], groups: RenderedGroup[] }[]} */
  const out = [];
  const walk = (/** @type {RenderedEntry[]} */ list, /** @type {RenderedGroup[]} */ groups) => {
    for (const entry of list) {
      if (entry.type === 'link') out.push({ link: entry, trail: groups.map((g) => g.label), groups });
      else walk(entry.entries, [...groups, entry]);
    }
  };
  walk(entries, trail);
  return out;
}

/** The structure of a rendered tree without its per-page state (open groups, current entry). */
function signature(entries) {
  return JSON.stringify(
    entries,
    (key, value) => (key === 'open' || key === 'current' ? undefined : value),
  );
}

/** The rendered tree as indented text. */
export function formatTree(entries, indent = '') {
  const lines = [];
  for (const entry of entries) {
    if (entry.type === 'group') {
      lines.push(`${indent}${entry.label}/`);
      lines.push(...formatTree(entry.entries, `${indent}  `));
    } else {
      lines.push(`${indent}${entry.label}  ->  ${entry.href}`);
    }
  }
  return lines;
}

// ---------------------------------------------------------------------------
// The checks (pure: no file access, so the self-test can drive them)
// ---------------------------------------------------------------------------

const hasProtocol = (/** @type {string} */ href) => /^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith('//');
const trimSlashes = (/** @type {string} */ value) => value.replace(/^\/+|\/+$/g, '');
const shownSlug = (/** @type {string} */ slug) => (slug === '' ? '(the site root)' : slug);

/**
 * Classify one sidebar href.
 * @returns {{ kind: 'external', href: string } | { kind: 'internal', slug: string } | { kind: 'unbased', href: string } | { kind: 'self-external', slug: string }}
 */
function classify(href, base, site) {
  const basePath = `/${trimSlashes(base)}`.replace(/\/$/, '');
  const prefix = basePath === '' ? '/' : `${basePath}/`;
  const toSlug = (/** @type {string} */ pathname) => trimSlashes(pathname.slice(prefix.length).replace(/[?#].*$/, ''));
  if (hasProtocol(href)) {
    const own = site ? `${site.replace(/\/+$/, '')}${prefix}` : null;
    if (own && (href === own.replace(/\/$/, '') || href.startsWith(own))) {
      return { kind: 'self-external', slug: trimSlashes(href.slice(own.length).replace(/[?#].*$/, '')) };
    }
    return { kind: 'external', href };
  }
  const pathname = href.replace(/[?#].*$/, '');
  if (pathname === basePath || pathname.startsWith(prefix)) return { kind: 'internal', slug: pathname === basePath ? '' : toSlug(href) };
  return { kind: 'unbased', href };
}

/**
 * @typedef {object} NavigationFacts
 * @property {RenderedEntry[]} tree The rendered sidebar.
 * @property {string[]} pages Slugs of every published (built) page; '' is the root.
 * @property {{ slug: string, reason: string }[]} excluded The deliberate exclusions.
 * @property {{ id: string, label: string, order: number }[]} sections The section registry.
 * @property {string[]} siteExclude Folders the site leaves out (the toolkit's `exclude`).
 * @property {{ trail: string[], directory: string, explicit: string[] }[]} generated Groups generated from a folder:
 *   the labels down to the group, the folder as a slug, and the slugs listed by hand in the same group.
 * @property {string} base The base path of the site.
 * @property {string} [site] The origin of the site.
 */

/**
 * Check the facts. Returns the faults found, each `[code] message`, and what
 * was counted.
 * @param {NavigationFacts} facts
 */
export function checkNavigation(facts) {
  const { tree, excluded, sections, siteExclude, generated, base, site } = facts;
  /** @type {string[]} */
  const faults = [];
  /** @type {string[]} */
  const notes = [];
  const fault = (/** @type {string} */ code, /** @type {string} */ message) => faults.push(`[${code}] ${message}`);
  const pages = new Set(facts.pages);
  const where = (/** @type {string[]} */ trail) => (trail.length ? trail.join(' > ') : 'the top level');

  // Sort every link into a page of the site or an external reference.
  /** @type {Map<string, { label: string, trail: string[] }[]>} */
  const listed = new Map();
  /** @type {{ label: string, href: string, trail: string[] }[]} */
  const externals = [];
  for (const { link, trail } of flatten(tree)) {
    const kind = classify(link.href, base, site);
    if (kind.kind === 'external') {
      externals.push({ label: link.label, href: link.href, trail });
    } else if (kind.kind === 'unbased') {
      fault('base-path', `"${link.label}" in ${where(trail)} links to ${link.href}, which is not under the base path ${base}.`);
    } else if (kind.kind === 'self-external') {
      fault(
        'external-is-a-page',
        `"${link.label}" in ${where(trail)} is written as an external link (${link.href}) but points into this site. List the page by its slug (${shownSlug(kind.slug)}) so that it is counted.`,
      );
    } else {
      const entries = listed.get(kind.slug) ?? [];
      entries.push({ label: link.label, trail });
      listed.set(kind.slug, entries);
    }
  }

  // No internal entry points to a missing page.
  for (const [slug, entries] of listed) {
    if (pages.has(slug)) continue;
    for (const entry of entries) {
      fault('missing-destination', `"${entry.label}" in ${where(entry.trail)} points to ${shownSlug(slug)}, and the built site has no such page.`);
    }
  }

  // Exactly once.
  for (const [slug, entries] of listed) {
    if (entries.length < 2) continue;
    fault(
      'duplicate',
      `${shownSlug(slug)} is in the sidebar ${entries.length} times: ${entries.map((e) => `"${e.label}" in ${where(e.trail)}`).join('; ')}. A page is listed once.`,
    );
  }

  // The exclusions are accounted for.
  const excludedSlugs = new Set();
  for (const { slug, reason } of excluded) {
    if (excludedSlugs.has(slug)) fault('exclusion-repeated', `${shownSlug(slug)} is in excludedFromNavigation more than once.`);
    excludedSlugs.add(slug);
    if (!reason || !String(reason).trim()) fault('exclusion-without-reason', `${shownSlug(slug)} is in excludedFromNavigation without a reason.`);
    if (!pages.has(slug)) {
      fault('stale-exclusion', `${shownSlug(slug)} is in excludedFromNavigation, and the built site has no such page. Remove the entry, or correct its slug.`);
    }
    for (const entry of listed.get(slug) ?? []) {
      fault(
        'excluded-but-listed',
        `${shownSlug(slug)} is in excludedFromNavigation and is also in the sidebar ("${entry.label}" in ${where(entry.trail)}). It is one or the other.`,
      );
    }
  }

  // Every published page is represented.
  for (const slug of [...pages].sort()) {
    if (listed.has(slug) || excludedSlugs.has(slug)) continue;
    fault(
      'omitted',
      `${shownSlug(slug)} is published and is not in the sidebar. Add it to a group in site/src/navigation.mjs, or to excludedFromNavigation with a reason.`,
    );
  }

  // Top-level groups follow the section registry.
  const published = [...sections].sort((a, b) => a.order - b.order).filter((section) => {
    if (!siteExclude.includes(section.id)) return true;
    notes.push(`Section "${section.label}" (${section.id}) is in the registry and is excluded from the site, so it has no group.`);
    return false;
  });
  const expected = published.map((s) => s.label);
  const actual = tree.map((entry) => entry.label);
  for (const entry of tree) {
    if (entry.type !== 'group') fault('top-level', `"${entry.label}" is a link at the top level of the sidebar. The top level holds one group per section.`);
  }
  if (JSON.stringify(expected) !== JSON.stringify(actual)) {
    fault(
      'top-level',
      `The top-level groups differ from docs/_meta/sections.yaml. Registry, in order: ${expected.join(', ')}. Sidebar: ${actual.join(', ')}.`,
    );
  } else {
    tree.forEach((entry, index) => {
      if (entry.type !== 'group') return;
      const id = published[index].id;
      for (const { link, trail } of flatten(entry.entries, [/** @type {RenderedGroup} */ (entry)])) {
        const kind = classify(link.href, base, site);
        if (kind.kind !== 'internal' || kind.slug === id || kind.slug.startsWith(`${id}/`)) continue;
        fault('wrong-section', `"${link.label}" (${shownSlug(kind.slug)}) is in ${where(trail)}, and it is not a page of the section "${id}".`);
      }
    });
  }

  // Groups generated from a folder.
  /** @type {{ trail: string[], directory: string, slugs: string[] }[]} */
  const generatedFound = [];
  for (const { trail, directory, explicit } of generated) {
    /** @type {RenderedEntry[]} */
    let level = tree;
    /** @type {RenderedGroup | undefined} */
    let group;
    for (const label of trail) {
      const matches = level.filter((entry) => entry.type === 'group' && entry.label === label);
      group = matches.length === 1 ? /** @type {RenderedGroup} */ (matches[0]) : undefined;
      if (!group) break;
      level = group.entries;
    }
    if (!group) {
      fault('generated-group', `The group ${where(trail)}, generated from ${directory}/, is not in the rendered sidebar exactly once.`);
      continue;
    }
    const slugs = [];
    for (const { link, trail: inner } of flatten(group.entries, [])) {
      const kind = classify(link.href, base, site);
      if (kind.kind !== 'internal') continue;
      if (explicit.includes(kind.slug)) continue;
      slugs.push(kind.slug);
      if (kind.slug !== directory && !kind.slug.startsWith(`${directory}/`)) {
        fault('generated-group', `${where([...trail, ...inner])} holds "${link.label}" (${shownSlug(kind.slug)}), which is not in the folder ${directory}/ the group is generated from.`);
      }
    }
    if (slugs.length === 0) {
      fault(
        'generated-group',
        `The group ${where(trail)}, generated from ${directory}/, came out empty. Check that the folder exists and that the directory carries the docs-folder prefix (DOCS_DIR in site/src/navigation.mjs).`,
      );
    }
    generatedFound.push({ trail, directory, slugs });
  }

  return {
    faults,
    notes,
    externals,
    generated: generatedFound,
    counts: {
      published: pages.size,
      listed: [...listed.keys()].filter((slug) => pages.has(slug)).length,
      excluded: excluded.length,
      external: externals.length,
      topLevel: actual,
    },
  };
}

/**
 * Check that each page renders the same sidebar, marks itself once, and has
 * its groups open.
 * @param {{ slug: string, tree: RenderedEntry[] | null }[]} rendered
 * @param {{ base: string, site?: string, excluded: string[] }} options
 */
export function checkPerPage(rendered, { base, site, excluded }) {
  /** @type {string[]} */
  const faults = [];
  const reference = rendered.find((page) => page.tree)?.tree;
  if (!reference) return ['[no-sidebar] No built page has a sidebar.'];
  const expected = signature(reference);
  for (const { slug, tree } of rendered) {
    if (!tree) {
      faults.push(`[no-sidebar] ${shownSlug(slug)} was built without a sidebar.`);
      continue;
    }
    if (signature(tree) !== expected) {
      faults.push(`[sidebar-differs] ${shownSlug(slug)} shows a different sidebar from the other pages.`);
      continue;
    }
    const current = flatten(tree).filter(({ link }) => link.current);
    if (excluded.includes(slug)) {
      if (current.length) faults.push(`[current-entry] ${shownSlug(slug)} is excluded from the sidebar, yet an entry is marked as the current page.`);
      continue;
    }
    const isOwn = (/** @type {{ link: RenderedLink }} */ { link }) => {
      const kind = classify(link.href, base, site);
      return kind.kind === 'internal' && kind.slug === slug;
    };
    // A page that is not in the sidebar at all is reported once, as omitted.
    if (!flatten(tree).some(isOwn)) continue;
    const own = current.filter(isOwn);
    if (current.length !== 1 || own.length !== 1) {
      faults.push(`[current-entry] ${shownSlug(slug)} marks ${current.length} sidebar entries as the current page; expected one, its own.`);
      continue;
    }
    const closed = own[0].groups.filter((group) => !group.open).map((group) => group.label);
    if (closed.length) faults.push(`[group-closed] On ${shownSlug(slug)} the group ${closed.join(' > ')} contains the current page and is closed.`);
  }
  return faults;
}

/**
 * The "previous" and "next" links of one built page that leave the site. They
 * follow the sidebar, which may hold an external link; a reader following
 * "next" must not be sent away.
 * @param {string} slug
 * @param {string} html
 */
export function checkPagination(slug, html) {
  /** @type {string[]} */
  const faults = [];
  for (const match of html.matchAll(/<a\b((?:"[^"]*"|'[^']*'|[^>"'])*)>/g)) {
    const rel = attribute(match[1], 'rel');
    const href = attribute(match[1], 'href');
    if ((rel === 'prev' || rel === 'next') && href && hasProtocol(href)) {
      faults.push(`[pagination-leaves-site] On ${shownSlug(slug)} the "${rel === 'prev' ? 'previous' : 'next'}" link goes to ${href}. Previous and next stay on the site.`);
    }
  }
  return faults;
}

/**
 * The groups of a sidebar configuration that are generated from a folder.
 * @param {any[]} sidebar The configuration, in Starlight's form.
 * @param {(directory: string) => string} toSlug Turns an `autogenerate.directory` into a slug under docs/.
 */
export function generatedGroups(sidebar, toSlug) {
  /** @type {{ trail: string[], directory: string, explicit: string[] }[]} */
  const out = [];
  const explicitSlugs = (/** @type {any[]} */ items) =>
    items.flatMap((item) => {
      if (typeof item === 'string') return [item];
      if (item && typeof item.slug === 'string') return [item.slug === 'index' ? '' : item.slug];
      if (item && Array.isArray(item.items)) return explicitSlugs(item.items);
      return [];
    });
  const walk = (/** @type {any[]} */ items, /** @type {string[]} */ trail) => {
    for (const item of items) {
      if (!item || typeof item !== 'object') continue;
      if (item.autogenerate) out.push({ trail, directory: toSlug(item.autogenerate.directory), explicit: explicitSlugs(items) });
      if (Array.isArray(item.items)) walk(item.items, [...trail, item.label]);
    }
  };
  walk(sidebar, []);
  return out;
}

// ---------------------------------------------------------------------------
// Reading the site
// ---------------------------------------------------------------------------

/** Every page of a built site: the folders of dist/ that hold an index.html. */
function builtPages(distDir) {
  /** @type {{ slug: string, file: string }[]} */
  const out = [];
  const walk = (/** @type {string} */ dir, /** @type {string} */ slug) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      if (entry.isDirectory()) {
        // Assets and the search index are not pages.
        if (slug === '' && (entry.name === '_astro' || entry.name === 'pagefind')) continue;
        walk(path.join(dir, entry.name), slug ? `${slug}/${entry.name}` : entry.name);
      } else if (entry.name === 'index.html') {
        out.push({ slug, file: path.join(dir, entry.name) });
      }
    }
  };
  walk(distDir, '');
  return out.sort((a, b) => a.slug.localeCompare(b.slug));
}

/**
 * Every page in the docs tree, as slugs, by the toolkit's rules: Markdown
 * files, no dot folder, nothing named `_meta`, none of the folders the site
 * excludes; an index file is its folder.
 */
function sourcePages(docsRoot, exclude, indexNames) {
  const names = new Set(indexNames.map((name) => name.toLowerCase()));
  /** @type {string[]} */
  const out = [];
  const walk = (/** @type {string} */ dir, /** @type {string} */ rel) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      if (entry.name.startsWith('.') || entry.name === '_meta') continue;
      const childRel = rel ? `${rel}/${entry.name}` : entry.name;
      if (entry.isDirectory()) {
        if (exclude.some((folder) => childRel === folder || childRel.startsWith(`${folder}/`))) continue;
        walk(path.join(dir, entry.name), childRel);
      } else if (/\.mdx?$/.test(entry.name) && !/^_meta\.mdx?$/.test(entry.name)) {
        const stem = entry.name.replace(/\.mdx?$/, '');
        out.push((names.has(stem.toLowerCase()) ? rel : `${rel ? `${rel}/` : ''}${stem}`).toLowerCase());
      }
    }
  };
  walk(docsRoot, '');
  return out.sort();
}

/** The toolkit's own helper that evaluates astro.config.mjs, and its YAML parser. */
async function toolkit() {
  let evalUrl;
  try {
    evalUrl = import.meta.resolve('@open-kitty/doc-toolkit/scripts/site-config-eval.mjs');
  } catch {
    throw new Error('the Doc Kitty toolkit is not installed; run `pnpm install --frozen-lockfile` in site/ first');
  }
  const { evaluateSiteConfig } = await import(evalUrl);
  const yaml = createRequire(evalUrl)('yaml');
  return { evaluateSiteConfig, yaml };
}

function parseArguments(argv) {
  const options = { dist: 'dist', base: process.env.DK_BASE ?? '/wayfinder', site: process.env.DK_SITE ?? 'https://open-kitty.github.io', selfTest: false, printTree: false, treeOnly: false };
  const positional = [];
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--self-test') options.selfTest = true;
    else if (arg === '--print-tree') options.printTree = true;
    else if (arg === '--tree-only') options.treeOnly = true;
    else if (arg === '--base' || arg === '--site') {
      const value = argv[(i += 1)];
      if (value === undefined) throw new Error(`${arg} needs a value`);
      options[arg.slice(2)] = value;
    } else if (arg.startsWith('--')) throw new Error(`unknown option ${arg}`);
    else positional.push(arg);
  }
  if (positional.length > 1) throw new Error('give one built directory');
  if (positional.length === 1) options.dist = positional[0];
  return options;
}

async function main() {
  let options;
  try {
    options = parseArguments(process.argv.slice(2));
  } catch (error) {
    console.error(`${TOOL}: ${/** @type {Error} */ (error).message}`);
    return 2;
  }
  if (options.selfTest) return selfTest();

  const distDir = path.resolve(options.dist);
  if (!existsSync(distDir) || !statSync(distDir).isDirectory()) {
    console.error(`${TOOL}: ${options.dist} is not a built site. Run \`pnpm run build\` first.`);
    return 2;
  }
  const built = builtPages(distDir);
  /** @type {string[]} */
  const paginationFaults = [];
  const rendered = built.map(({ slug, file }) => {
    const html = readFileSync(file, 'utf8');
    paginationFaults.push(...checkPagination(slug, html));
    return { slug, tree: parseSidebar(html) };
  });
  const tree = rendered.find((page) => page.tree)?.tree;
  if (!tree) {
    console.error(`${TOOL}: no page in ${options.dist} has a sidebar.`);
    return 2;
  }
  if (options.printTree || options.treeOnly) console.log(formatTree(tree).join('\n'));
  if (options.treeOnly) return 0;

  let config;
  let registry;
  let navigation;
  let docsRoot;
  try {
    const { evaluateSiteConfig, yaml } = await toolkit();
    ({ config } = evaluateSiteConfig({ siteRoot: SITE_DIR, tool: TOOL }));
    if (!config?.docsRoot) throw new Error('astro.config.mjs does not name a docs folder');
    docsRoot = config.docsRoot;
    registry = yaml.parse(readFileSync(path.join(docsRoot, '_meta', 'sections.yaml'), 'utf8'));
    navigation = await import(pathToFileURL(path.join(SITE_DIR, 'src', 'navigation.mjs')).href);
  } catch (error) {
    console.error(`${TOOL}: could not read the site configuration: ${/** @type {Error} */ (error).message}`);
    return 2;
  }

  const faults = [];
  const toSlug = (/** @type {string} */ directory) => {
    const rel = path.relative(docsRoot, path.resolve(SITE_DIR, directory)).split(path.sep).join('/');
    if (rel.startsWith('..')) faults.push(`[generated-group] The directory ${directory} of a generated group is outside the docs folder.`);
    return rel.toLowerCase();
  };
  const result = checkNavigation({
    tree,
    pages: built.map((page) => page.slug),
    excluded: navigation.excludedFromNavigation,
    sections: registry.sections,
    siteExclude: config.exclude,
    generated: generatedGroups(navigation.sidebar, toSlug),
    base: options.base,
    site: options.site,
  });
  faults.push(...result.faults);
  faults.push(...checkPerPage(rendered, { base: options.base, site: options.site, excluded: navigation.excludedFromNavigation.map((e) => e.slug) }));
  faults.push(...paginationFaults);

  // The built pages are the inventory. A page in docs/ that was not built is
  // reported, because the check would otherwise pass without having seen it.
  const builtSet = new Set(built.map((page) => page.slug));
  const source = sourcePages(docsRoot, config.exclude, config.names ?? ['index']);
  for (const slug of source) {
    if (!builtSet.has(slug)) {
      faults.push(`[not-built] ${shownSlug(slug)} is in docs/ and was not built. If drafts were withheld, build with DK_PUBLISH_DRAFTS=on, as the deployment does.`);
    }
  }
  const sourceSet = new Set(source);
  const generatedPages = built.filter((page) => !sourceSet.has(page.slug)).map((page) => page.slug);

  const { counts } = result;
  console.log(`${TOOL}: ${counts.published} published page(s) in ${options.dist}; ${counts.listed} in the sidebar; ${counts.excluded} deliberately excluded; ${counts.external} external link(s).`);
  console.log(`  top-level groups: ${counts.topLevel.join(', ')}`);
  for (const note of result.notes) console.log(`  note: ${note}`);
  for (const { slug, reason } of navigation.excludedFromNavigation) console.log(`  excluded: ${shownSlug(slug)} (${reason})`);
  for (const { label, href, trail } of result.externals) console.log(`  external, not a page: "${label}" in ${trail.join(' > ')} -> ${href}`);
  for (const { trail, directory, slugs } of result.generated) console.log(`  generated from ${directory}/: ${trail.join(' > ')} -> ${slugs.join(', ') || '(nothing)'}`);
  if (generatedPages.length) console.log(`  built without a file in docs/: ${generatedPages.map(shownSlug).join(', ')}`);

  if (faults.length) {
    console.error(`\n${TOOL}: FAILED with ${faults.length} fault(s):`);
    for (const message of faults) console.error(`  ✗ ${message}`);
    return 1;
  }
  console.log(`${TOOL}: OK. Every published page is in the sidebar once or is deliberately excluded; every entry resolves; the top-level groups match docs/_meta/sections.yaml.`);
  return 0;
}

// ---------------------------------------------------------------------------
// Self-test: a small made-up site, broken in one way at a time
// ---------------------------------------------------------------------------

/** Render entries the way Starlight does, closely enough for the parser. */
function renderForTest(entries, currentSlug) {
  const item = (/** @type {any} */ entry) => {
    if (entry.entries) {
      const open = JSON.stringify(entry).includes(`"/base/${currentSlug}/"`) ? ' open' : '';
      return `<li><details${open}><summary><span class="group-label"><span class="large">${entry.label}</span></span><svg viewBox="0 0 1 1"><path d="m1 1"/></svg></summary><ul>${entry.entries.map(item).join('')}</ul></details></li>`;
    }
    const current = entry.href === `/base/${currentSlug}/` ? ' aria-current="page"' : '';
    return `<li><a href="${entry.href}"${current} class="x"><span>${entry.label}</span></a></li>`;
  };
  return `<html><body><nav class="sidebar print:hidden" aria-label="Main"><script>if (1 < 2 && 3 > 2) {}</script><ul class="top-level">${entries.map(item).join('')}</ul></nav><nav><a href="/base/elsewhere/">not the sidebar</a></nav></body></html>`;
}

/**
 * The same entries as the toolkit renders them when a group's first entry is its
 * overview: the group's label is the link, and the overview is not listed below it.
 */
function renderTitledForTest(entries, currentSlug) {
  const item = (/** @type {any} */ entry) => {
    if (entry.entries) {
      const open = JSON.stringify(entry).includes(`"/base/${currentSlug}/"`) ? ' open' : '';
      const [first, ...rest] = entry.entries;
      if (first && !first.entries && first.label === 'Overview') {
        const current = first.href === `/base/${currentSlug}/` ? ' aria-current="page"' : '';
        return `<li class="dk-group dk-disclosure"><a href="${first.href}"${current} class="dk-group__label large"><span>${entry.label}</span></a><details id="g"${open}><summary aria-label="Toggle ${entry.label}"><svg viewBox="0 0 1 1"><path d="m1 1"/></svg></summary><ul>${rest.map(item).join('')}</ul></details></li>`;
      }
      return `<li><details${open}><summary><span class="group-label"><span class="large">${entry.label}</span></span></summary><ul>${entry.entries.map(item).join('')}</ul></details></li>`;
    }
    const current = entry.href === `/base/${currentSlug}/` ? ' aria-current="page"' : '';
    return `<li><a href="${entry.href}"${current} class="x"><span>${entry.label}</span></a></li>`;
  };
  return `<html><body><nav class="sidebar" aria-label="Main"><ul class="top-level">${entries.map(item).join('')}</ul></nav></body></html>`;
}

function selfTest() {
  const link = (/** @type {string} */ label, /** @type {string} */ slug) => ({ label, href: `/base/${slug}/` });
  const groupOf = (/** @type {string} */ label, /** @type {any[]} */ entries) => ({ label, entries });
  const sections = [
    { id: 'guide', label: 'Guide', order: 10 },
    { id: 'hidden', label: 'Hidden evidence', order: 30 },
    { id: 'log', label: 'Log', order: 20 },
  ];
  const good = () => ({
    pages: ['', 'guide', 'guide/one', 'guide/two', 'guide/people', 'guide/people/ann', 'guide/template', 'log', 'log/first'],
    excluded: [
      { slug: '', reason: 'the root' },
      { slug: 'guide/template', reason: 'a template' },
    ],
    sidebar: [
      groupOf('Guide', [
        link('Overview', 'guide'),
        link('One &amp; only', 'guide/one'),
        groupOf('More', [link('Two', 'guide/two'), { label: 'Elsewhere', href: 'https://example.org/research/' }]),
        groupOf('People', [link('People', 'guide/people'), link('Ann', 'guide/people/ann')]),
      ]),
      groupOf('Log', [link('Overview', 'log'), link('First', 'log/first')]),
    ],
    generated: [{ trail: ['Guide', 'People'], directory: 'guide/people', explicit: [] }],
    sections,
  });
  const run = (/** @type {ReturnType<typeof good>} */ site, render = renderForTest) => {
    const rendered = site.pages.map((slug) => ({ slug, tree: parseSidebar(render(site.sidebar, slug)) }));
    const tree = /** @type {RenderedEntry[]} */ (rendered[0].tree);
    const result = checkNavigation({ tree, pages: site.pages, excluded: site.excluded, sections: site.sections, siteExclude: ['hidden'], generated: site.generated, base: '/base', site: 'https://example.test' });
    return { ...result, faults: [...result.faults, ...checkPerPage(rendered, { base: '/base', site: 'https://example.test', excluded: site.excluded.map((e) => e.slug) })] };
  };

  /** @type {[string, string | null, (site: ReturnType<typeof good>) => void][]} */
  const cases = [
    ['a consistent site passes', null, () => {}],
    ['an omitted page is detected', 'omitted', (s) => { s.sidebar[1].entries.pop(); }],
    ['a duplicate entry is detected', 'duplicate', (s) => { s.sidebar[1].entries.push(link('One again', 'guide/one')); }],
    ['an invalid internal destination is detected', 'missing-destination', (s) => { s.sidebar[0].entries.push(link('Ghost', 'guide/ghost')); }],
    ['an excluded page that is also listed is detected', 'excluded-but-listed', (s) => { s.sidebar[0].entries.push(link('Template', 'guide/template')); }],
    ['an exclusion for a page that no longer exists is detected', 'stale-exclusion', (s) => { s.excluded.push({ slug: 'guide/gone', reason: 'was a template' }); }],
    ['an exclusion without a reason is detected', 'exclusion-without-reason', (s) => { s.excluded[1].reason = ' '; }],
    ['an external link that points into the site is detected', 'external-is-a-page', (s) => { s.sidebar[1].entries.push({ label: 'Disguised', href: 'https://example.test/base/log/first/' }); }],
    ['an internal link without the base path is detected', 'base-path', (s) => { s.sidebar[1].entries.push({ label: 'Unbased', href: '/log/first/' }); }],
    ['top-level groups out of registry order are detected', 'top-level', (s) => { s.sidebar.reverse(); }],
    ['a top-level group the registry does not have is detected', 'top-level', (s) => { s.sidebar.push(groupOf('Hidden evidence', [])); }],
    ['a page under another section is detected', 'wrong-section', (s) => { s.sidebar[0].entries.push(s.sidebar[1].entries.pop()); }],
    ['a generated group that came out empty is detected', 'generated-group', (s) => { s.sidebar[0].entries[3].entries = []; s.pages = s.pages.filter((p) => !p.startsWith('guide/people')); }],
    ['a generated group holding a page of another folder is detected', 'generated-group', (s) => { s.sidebar[0].entries[3].entries.push(s.sidebar[0].entries.splice(1, 1)[0]); }],
  ];

  let failed = 0;
  for (const [name, code, mutate] of cases) {
    const site = good();
    mutate(site);
    const { faults } = run(site);
    const ok = code === null ? faults.length === 0 : faults.some((message) => message.startsWith(`[${code}]`));
    if (!ok) failed += 1;
    console.log(`${ok ? '✓' : '✗'} ${name}${code ? ` [${code}]` : ''}`);
    if (!ok) console.log(`    faults reported: ${faults.length ? faults.join(' | ') : 'none'}`);
    else if (code) console.log(`    ${faults.find((message) => message.startsWith(`[${code}]`))}`);
  }

  // The parser itself: labels decoded, externals kept, groups nested, state read.
  const parsed = parseSidebar(renderForTest(good().sidebar, 'guide/people/ann')) ?? [];
  const flat = flatten(parsed);
  const parserChecks = [
    ['the parser reads nested groups', parsed.length === 2 && parsed[0].type === 'group' && parsed[0].entries.length === 4],
    ['the parser decodes labels', flat[1]?.link.label === 'One & only'],
    ['the parser marks the current entry and its open groups', flat.filter((e) => e.link.current).length === 1 && flat.find((e) => e.link.current)?.groups.every((g) => g.open) === true],
    ['the parser leaves closed groups closed', parsed[1].type === 'group' && parsed[1].open === false],
    ['the parser ignores navigation outside the sidebar', !flat.some((e) => e.link.href === '/base/elsewhere/')],
    ['groups generated from a folder are read from the configuration', JSON.stringify(generatedGroups([{ label: 'A', items: [{ label: 'x', slug: 'a/x' }, { label: 'B', items: [{ autogenerate: { directory: 'docs/a/b' } }] }] }], (d) => d.replace('docs/', ''))) === JSON.stringify([{ trail: ['A', 'B'], directory: 'a/b', explicit: [] }])],
  ];
  for (const [name, ok] of parserChecks) {
    if (!ok) failed += 1;
    console.log(`${ok ? '✓' : '✗'} ${name}`);
  }

  // A group whose label is the link to its overview is the same group to every check.
  const titled = parseSidebar(renderTitledForTest(good().sidebar, 'guide')) ?? [];
  const titledChecks = [
    ['a group titled by its overview link keeps its label and counts the overview once, as its first entry',
      titled.length === 2 && titled[0].type === 'group' && titled[0].label === 'Guide' && titled[0].entries.length === 4 &&
      titled[0].entries[0].type === 'link' && titled[0].entries[0].href === '/base/guide/' && titled[0].entries[0].current && titled[0].open],
    ['a consistent site passes with titled groups', run(good(), renderTitledForTest).faults.length === 0],
    ['a titled group with no children does not give its label to the next group', (() => {
      const html = '<nav class="sidebar"><ul><li class="dk-group"><a href="/base/solo/" class="dk-group__label"><span>Solo</span></a></li><li><details><summary><span>Next</span></summary><ul><li><a href="/base/next/one/"><span>One</span></a></li></ul></details></li></ul></nav>';
      const tree = parseSidebar(html) ?? [];
      return tree.length === 2 && tree[0].type === 'link' && tree[0].href === '/base/solo/' && tree[1].type === 'group' && tree[1].label === 'Next' && tree[1].entries.length === 1;
    })()],
    ['an omitted page is still detected with titled groups', run((() => { const s = good(); s.sidebar[1].entries.pop(); return s; })(), renderTitledForTest).faults.some((m) => m.startsWith('[omitted]'))],
    ['a duplicate entry is still detected with titled groups', run((() => { const s = good(); s.sidebar[1].entries.push(link('Guide again', 'guide')); return s; })(), renderTitledForTest).faults.some((m) => m.startsWith('[duplicate]'))],
  ];
  for (const [name, ok] of titledChecks) {
    if (!ok) failed += 1;
    console.log(`${ok ? '✓' : '✗'} ${name}`);
  }

  const footer = (/** @type {string} */ href) => `<main></main><footer><a href="${href}" rel="next" class="x"><span>Next</span></a></footer>`;
  const paginationChecks = [
    ['a next link that leaves the site is detected', checkPagination('guide/two', footer('https://example.org/research/')).length === 1],
    ['a next link that stays on the site passes', checkPagination('guide/two', footer('/base/log/')).length === 0],
  ];
  for (const [name, ok] of paginationChecks) {
    if (!ok) failed += 1;
    console.log(`${ok ? '✓' : '✗'} ${name}`);
  }

  const total = cases.length + parserChecks.length + titledChecks.length + paginationChecks.length;
  if (failed) {
    console.error(`${TOOL} --self-test: FAILED, ${failed} of ${total} case(s) did not behave as expected.`);
    return 1;
  }
  console.log(`${TOOL} --self-test: OK, ${total} case(s).`);
  return 0;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = await main();
}
