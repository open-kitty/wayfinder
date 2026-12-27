// @ts-check
import { defineConfig } from 'astro/config';
import { defineDocKittyIntegrations } from '@open-kitty/doc-toolkit/config';
import { openKittyTheme } from '@open-kitty/design/doc-kitty';
import { DOCS_DIR, sidebar } from './src/navigation.mjs';

// The knowledge base is the docs/ tree at the repository root; this site/ project
// only renders it. GitHub Pages serves a project site under /<repo>. SITE and BASE
// can be overridden for a local preview at the domain root.
const SITE = process.env.DK_SITE ?? 'https://open-kitty.github.io';
const BASE = process.env.DK_BASE ?? '/wayfinder';

export default defineConfig({
  site: SITE,
  base: BASE,
  integrations: defineDocKittyIntegrations({
    title: 'Wayfinder',
    description:
      'A compass for architectural evolution: the architectural knowledge repository of the Spec Kitty ecosystem.',
    // MUST equal the site `base` above.
    base: BASE,
    // MUST equal the loader `base` in src/content.config.ts.
    docsDir: DOCS_DIR,
    // The grouped sidebar, written by hand in src/navigation.mjs: an interim
    // realisation until the toolkit can group pages independently of folders.
    // Remove this line to return to the sidebar generated from the folders and
    // docs/_meta/sections.yaml.
    sidebar,
    // Each page links its file on GitHub ("source") and GitHub's editor ("Edit page").
    // The docs tree sits outside site/, so the source link needs siteDir, and the edit
    // base ends in site/: the page's ../docs/... path then leads to docs/... in the
    // repository. An edit proposed there is a pull request like any other.
    repository: { provider: 'github', repo: 'open-kitty/wayfinder', branch: 'main', siteDir: 'site' },
    starlight: {
      // Keeps "previous" and "next" on the site: they step over the sidebar's
      // external link. Remove it together with `sidebar`.
      routeMiddleware: './src/navigation.mjs',
      editLink: { baseUrl: 'https://github.com/open-kitty/wayfinder/edit/main/site/' },
    },
    // The Open Kitty look (@open-kitty/design), with Wayfinder's canvas styles layered on it.
    theme: { extends: openKittyTheme, customCss: ['./src/styles/canvas.css'] },
    markua: true,
    // A printed page drops the screen chrome and prints on white, also from dark mode.
    print: true,
    // The pages use GitHub alert syntax so they read the same on GitHub and on the site.
    githubAlerts: true,
    // Mermaid renders in the browser: the build has no Chromium, so the toolkit
    // falls back to client rendering.
    diagrams: true,
    indexBasename: ['README'],
    // The research evidence (docs/research: reports, records and probe files) is kept in the
    // repository and not published on the site, on the Architect's decision of 2026-12-01.
    exclude: ['research'],
    // Page comments (toolkit 0.10.0, ADR-0094): a giscus thread after each published page,
    // stored in the Discussions of open-kitty/open-kitty.github.io, the org hub every Open Kitty
    // site shares. Each site keeps the default `specific` mapping and prefixes its terms with its
    // own repository name; giscus loads only when the reader presses "Load comments".
    feedback: {
      comments: {
        provider: 'giscus',
        giscus: {
          repo: 'open-kitty/open-kitty.github.io',
          repoId: 'R_kgDOWYIjyQ',
          category: 'Page comments',
          categoryId: 'DIC_kwDOWYIjyc4DOf2R',
          termPrefix: 'wayfinder:',
        },
      },
    },
  }),
});
