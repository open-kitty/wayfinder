import { llmsTxtRoute } from '@open-kitty/doc-toolkit/routes';

export const GET = llmsTxtRoute({
  title: 'Wayfinder',
  // The doc-kitty-mcp line; matches links.mcp in api/index.json.ts.
  links: { mcp: true },
  description: 'The architectural knowledge repository of the Spec Kitty ecosystem.',
  // Written right after the summary. Read relative to the site root (site/), the
  // folder the build runs from.
  preamble: { file: 'src/llms-preamble.md' },
});
