import { agentPageRoute } from '@open-kitty/doc-toolkit/routes';

// One JSON record per published page. api/index.json links each page's record once this
// route exists, and the doc-kitty-mcp server needs those links to list, search and read pages.
const route = agentPageRoute();
export const getStaticPaths = route.getStaticPaths;
export const GET = route.GET;
