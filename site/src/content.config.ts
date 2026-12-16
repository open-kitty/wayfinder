import { defineCollection } from 'astro:content';
import { docKittyDocsSchema, docKittyDocsLoader } from '@open-kitty/doc-toolkit/schema';

export const collections = {
  docs: defineCollection({
    // The content root is the repository's docs/ tree, one level up from site/.
    // It MUST match `docsDir` in astro.config.mjs; the index name is read from there.
    loader: docKittyDocsLoader({ base: '../docs' }),
    schema: docKittyDocsSchema(),
  }),
};
