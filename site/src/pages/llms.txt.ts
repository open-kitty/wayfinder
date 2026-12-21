import { llmsTxtRoute } from '@open-kitty/doc-toolkit/routes';

export const GET = llmsTxtRoute({
  title: 'Wayfinder',
  description: 'The architectural knowledge repository of the Spec Kitty ecosystem.',
  // Written right after the summary. Read relative to the site root (site/), the
  // folder the build runs from.
  preamble: { file: 'src/llms-preamble.md' },
});
