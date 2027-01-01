// @ts-check
/*
 * The site's navigation: the sidebar, written by hand.
 *
 * What this is. The grouped sidebar of the Wayfinder site, passed to the Doc
 * Kitty toolkit as its `sidebar` option by ../astro.config.mjs. It groups pages
 * for readers. It moves no file and changes no address: a group here is not a
 * folder, and a label here is presentation only. A page's title, text, status
 * and location are whatever the page itself says.
 *
 * Why it is written by hand. The toolkit's generated sidebar can only group by
 * folder. The Architect's direction of 7 December 2026
 * (docs/context/architect-direction-2026-12-07-navigation.md) accepts this
 * file as an INTERIM realisation, until the toolkit can express logical groups
 * independently of directories. It is kept in this one module so that it can
 * be replaced in one step. Removing the `sidebar` option and the
 * `routeMiddleware` line from ../astro.config.mjs returns the site to the
 * generated sidebar. That file also takes DOCS_DIR from here; keep that
 * constant, or inline it there, if this module is deleted.
 *
 * How to add a page.
 *   1. Add one `page('Short label', '<slug>')` line to the group it belongs
 *      to. The slug is the page's path under docs/ without `.md`; a folder's
 *      README.md is the folder itself (`plans/charter-composition`).
 *   2. A page in a folder listed with `folder(...)` needs no line: that group
 *      is generated from the folder. No group is generated today.
 *   3. Add the page to its hub (the README.md of its section), under the same
 *      heading and in the same order, so that a reader on GitHub sees the same
 *      map.
 *   4. To keep a page out of the sidebar on purpose, add it to
 *      `excludedFromNavigation` below, with the reason, and link it from a hub.
 *   5. Run `npm run build` and then `npm run check:navigation`. The check reads
 *      the sidebar of the built site and fails when a published page is
 *      missing, listed twice, or listed but absent.
 *
 * A group and its overview. Where a group has an overview page, it is the
 * group's first item, written with `overview(...)`. Selecting the group opens
 * that page; the chevron beside it opens and closes the group. A group with no
 * overview page is a plain toggle. The same holds at every depth.
 *
 * Rules the check enforces. Every published page appears exactly once, or is
 * in `excludedFromNavigation`. The top-level groups are the sections of
 * docs/_meta/sections.yaml that the site publishes, with the same labels, in
 * the same order, and each holds only pages of its own section.
 *
 * Order. Orientation pages come first. Dated direction records and changelog
 * entries are newest first. Everything else is in reading order.
 *
 * Previous and next. The links at the foot of a page follow the order of this
 * sidebar. `onRequest`, at the end of this file, keeps them on the site: they
 * step over an external link.
 */

/**
 * The folder that holds the pages, as Astro records it relative to this
 * project. It MUST equal `docsDir` in ../astro.config.mjs. A generated group
 * needs it as a prefix (Doc Kitty ADR-0029); without it the group is empty.
 */
export const DOCS_DIR = '../docs';

/** A page of this site, by slug, with the label the sidebar shows. */
const page = (label, slug) => ({ label, slug });

/**
 * A group's overview page: the page a reader gets by selecting the group itself.
 * It is the FIRST item of its group. The mark is the Doc Kitty toolkit's
 * (`data-dk-group-index`, doc-kitty ADR-0091): with a toolkit that reads it, the
 * group's label is the link to this page and the page is not listed again below
 * it (toolkit 0.8.3 and later). A toolkit that does not read it lists the page as
 * the group's first entry, under `label`. The label is also what "previous" and "next" fall back to.
 */
const overview = (slug, label = 'Overview') => ({ label, slug, attrs: { 'data-dk-group-index': '' } });

/** A group that exists only here. It starts closed and opens for the current page. */
const group = (label, items, { collapsed = true } = {}) => ({ label, collapsed, items });

/**
 * A group generated from a folder under docs/. Use it only where the generated
 * result is the intended one: the folder's own index first, then its pages by
 * file name. A page with `sidebar.order` sorts before the index, and each page
 * shows its own title.
 */
const folder = (label, directory, { collapsed = true } = {}) => ({
  label,
  collapsed,
  items: [{ autogenerate: { directory: `${DOCS_DIR}/${directory}` } }],
});

/** A link that leaves the site. It is not a page of the site and is labelled as external. */
const external = (label, href) => ({
  label,
  link: href,
  attrs: { rel: 'external', 'data-external': 'true' },
});

/**
 * Published pages that are deliberately not in the sidebar. This is the only
 * such list. Each entry is a slug ('' is the site root) and the reason. The
 * navigation check fails when a published page is neither in the sidebar nor
 * here, when an entry here is also in the sidebar, and when an entry here no
 * longer exists.
 */
export const excludedFromNavigation = [
  { slug: '', reason: 'The home page. The site title links to it from every page.' },
  {
    slug: 'adr/template',
    reason: 'A template, not a decision record. Linked from the Decision Records hub.',
  },
  {
    slug: 'changelog/page/2',
    reason: 'Generated by the toolkit: a further page of the section listing of published pages, reached from the listing itself.',
  },
  {
    slug: 'changelog/page/3',
    reason: 'Generated by the toolkit: a further page of the section listing of published pages, reached from the listing itself.',
  },
  {
    slug: 'context/page/2',
    reason: 'Generated by the toolkit: a further page of the section listing of published pages, reached from the listing itself.',
  },
  {
    slug: 'context/page/3',
    reason: 'Generated by the toolkit: a further page of the section listing of published pages, reached from the listing itself.',
  },
];

/** The sidebar, in the form Starlight takes. */
export const sidebar = [
  group('Context', [
    overview('context'),
    page('Vision', 'context/vision'),
    page('Principles', 'context/principles'),
    // The principal methodology (the Architect's direction of 2026-12-11) and its worked examples.
    page('Methodology (OCDD)', 'context/methodology'),
    page('OCDD in practice', 'context/methodology-in-practice'),
    // A conceptual foundation named by the Architect on 2026-12-12.
    page('Sense-making meta model', 'context/sense-making-meta-model'),
    page('Glossary', 'context/glossary'),
    // Listed, not generated: the hub's reading order is not file-name order.
    group('Audiences', [
      overview('context/audience'),
      page('The Innocent Bystander', 'context/audience/innocent-bystander'),
      page('The Software Engineer', 'context/audience/software-engineer'),
      page('The Architect (reader)', 'context/audience/architect'),
      page('The Kitty Maintainer', 'context/audience/kitty-maintainer'),
    ]),
    // The three kinds are those docs/context/founding-sources.md defines.
    group('Source records', [
      overview('context/founding-sources', 'About the source records'),
      // Reading order.
      group('Founding sources', [
        page('Inception dossier', 'context/inception-dossier'),
        page('Inception brief', 'context/inception-brief'),
        page('Rulings on the inception review', 'context/architect-rulings-2026-11-29'),
      ]),
      // Reading order: each proposal, then the assignments that came with it.
      group('Proposals and briefs', [
        page('Strategic domain proposal', 'context/strategic-domain-proposal'),
        page('Strategic domain design brief', 'context/strategic-domain-design-brief'),
        page('Charter composition proposal', 'context/charter-composition-proposal'),
        page('Charter composition brief', 'context/charter-composition-brief'),
        page('Charter composition follow-up brief', 'context/charter-composition-follow-up-brief'),
      ]),
      // Newest first. A new record goes at the top. Add the year to the labels
      // once the list spans two years.
      group("Architect's direction", [
        page('1 Jan 2027 · Which documents go through custody', 'context/operator-ruling-2027-01-01-governance-documents-through-custody'),
        page("1 Jan 2027 · A repository's external identifier", 'context/operator-ruling-2027-01-01-repository-external-identifier'),
        page('1 Jan 2027 · Custody service: who starts it', 'context/operator-disposition-2027-01-01-custody-service-lifecycle'),
        page('31 Dec · Information outlives applications', 'context/architect-direction-2026-12-31-information-outlives-applications'),
        page('30 Dec · Execution-service direction: approval', 'context/architect-approval-2026-12-30-execution-service'),
        page('30 Dec · Execution service and extraction: disposition', 'context/architect-disposition-2026-12-30-execution-service'),
        page('29 Dec · Retirement, compatibility, reachability', 'context/architect-clarifications-2026-12-29-retirement-compatibility-reachability'),
        page('28 Dec · Core transition actions: rulings', 'context/operator-rulings-2026-12-28-core-transition-actions'),
        page('28 Dec · Shared context and authority: requirements', 'context/operator-requirements-2026-12-28-shared-context-and-authority'),
        page('28 Dec · Constraint-aware delivery: trial', 'context/architect-disposition-2026-12-28-constraint-aware-delivery'),
        page('28 Dec · Required review and merge authority: decisions', 'context/architect-decisions-2026-12-28-required-review-and-merge-authority'),
        page('28 Dec · Partial landing and approval: answers', 'context/architect-answers-2026-12-28-landing-and-approval'),
        page('28 Dec · Core S1b-α questions: evidence', 'context/core-s1b-alpha-questions-2026-12-28'),
        page('28 Dec · Design studio: landing confirmation', 'context/architect-confirmation-2026-12-28-design-studio-landing'),
        page('28 Dec · Design article refined: re-approval', 'context/architect-reapproval-2026-12-28-design-article-refinement'),
        page('28 Dec · Design studio: approval', 'context/architect-approval-2026-12-28-design-studio'),
        page('28 Dec · Undertaking custody and identity: answers', 'context/architect-answers-2026-12-28-left-luggage'),
        page('28 Dec · Curation pass: landing confirmation', 'context/architect-confirmation-2026-12-28-curation-landing'),
        page('28 Dec · Curation pass: approvals', 'context/architect-approvals-2026-12-28-curation-pass'),
        page('27 Dec · Kitty Variation home: correction', 'context/architect-correction-2026-12-27-kitty-variation-home'),
        page('27 Dec · EUPL relicensing: Operator decisions', 'context/operator-decision-2026-12-27-eupl-licensing'),
        page('26 Dec · Delivery and preservation: guidance', 'context/architect-guidance-2026-12-26-delivery-and-preservation'),
        page('26 Dec · Events 13.0.0 full cut: ruling', 'context/architect-ruling-2026-12-26-events-full-cut'),
        page('26 Dec · Operation Ghost Town: dispositions', 'context/architect-disposition-2026-12-26-ghost-town'),
        page('25 Dec · Events write contract: rulings', 'context/architect-rulings-2026-12-25-events-write-contract'),
        page('25 Dec · Architectural affordances: direction', 'context/architect-direction-2026-12-25-architectural-affordances'),
        page('25 Dec · Events persistence and checkout independence', 'context/architect-rulings-2026-12-25-events-persistence-and-checkout-independence'),
        page('25 Dec · Events persistence and continuity: rulings', 'context/architect-rulings-2026-12-25-events-persistence-and-continuity'),
        page('25 Dec · Ecosystem evaluation and curation (Operator-endorsed)', 'context/operator-evaluation-2026-12-25-ecosystem-curation'),
        page('25 Dec · Events reads and storage boundary: rulings', 'context/architect-rulings-2026-12-25-events-reads-and-storage-boundary'),
        page('25 Dec · Events 402: progression disposition', 'context/architect-disposition-2026-12-25-events-402-undertaking-progression'),
        page('25 Dec · Events ledger and write route: rulings', 'context/architect-rulings-2026-12-25-events-ledger-and-write-route'),
        page('25 Dec · orchestrator-api withdrawal: Operator decisions', 'context/operator-decisions-2026-12-25-orchestrator-api-withdrawal'),
        page('24 Dec · Events 13: the Architect\'s answers', 'context/architect-answers-2026-12-24-events-13'),
        page('24 Dec · Front Door II: dispositions', 'context/architect-disposition-2026-12-24-front-door-ii'),
        page('23 Dec · Afterimage: retirement commission', 'context/architect-commission-2026-12-23-afterimage-retirement'),
        page('22 Dec · Charter supplies the definition: direction', 'context/architect-direction-2026-12-22-charter-supplies-the-definition'),
        page('22 Dec · Wayfinder labels: Operator answers', 'context/operator-answers-2026-12-22-wayfinder-labels'),
        page('22 Dec · Lifecycle outcomes and capabilities: ruling', 'context/architect-ruling-2026-12-22-lifecycle-outcomes-and-executable-capabilities'),
        page('22 Dec · Crossroads: dispositions and curation', 'context/architect-disposition-2026-12-22-crossroads'),
        page('21 Dec · Reconciliation: commission', 'context/architect-commission-2026-12-21-wayfinder-reconciliation'),
        page('21 Dec · Crossroads and Saving Grace: context', 'context/architect-handover-2026-12-21-crossroads-saving-grace'),
        page('21 Dec · Definitions, trust and API: rulings', 'context/architect-rulings-2026-12-21-definition-continuity-execution-trust-api'),
        page('21 Dec · Common Ground: commission', 'context/architect-commission-2026-12-21-common-ground'),
        page('21 Dec · Unavailable provider: #8334 transitional', 'context/architect-disposition-2026-12-21-unavailable-provider-transitional'),
        page('21 Dec · Keystone reconciliation: answers', 'context/architect-answers-2026-12-21-keystone-reconciliation'),
        page('21 Dec · Keystone × Clockwork: consolidated handover', 'context/architect-handover-2026-12-21-keystone-consolidated'),
        page('21 Dec · Keystone gaps: rulings', 'context/architect-rulings-2026-12-21-keystone-gaps'),
        page('20 Dec · Keystone Q1–Q4, as relayed', 'context/architect-disposition-2026-12-20-keystone-q1-q4'),
        page('20 Dec · Keystone × Clockwork: commission', 'context/architect-commission-2026-12-20-keystone-clockwork'),
        page('20 Dec · Keystone D1–D4, as relayed', 'context/architect-disposition-2026-12-20-keystone-d1-d4'),
        page('20 Dec · Keystone × Clockwork: handover', 'context/architect-handover-2026-12-20-keystone-clockwork'),
        page('20 Dec · G-11 dispositions, as relayed', 'context/architect-disposition-2026-12-20-g11'),
        page('20 Dec · Clockwork Q5: answer', 'context/architect-answer-2026-12-20-clockwork-q5'),
        page('20 Dec · Outstanding decisions: rulings', 'context/architect-rulings-2026-12-20-outstanding-decisions'),
        page('20 Dec · Clockwork: answers, as relayed', 'context/architect-answers-2026-12-20-clockwork'),
        page('20 Dec · Canary: disposition, as relayed', 'context/architect-direction-2026-12-20-canary-mutation-signal'),
        page('20 Dec · Forward Bearings: dispositions, as relayed', 'context/architect-disposition-2026-12-20-forward-bearings'),
        page('19 Dec · Provisioning and product composition: answers', 'context/architect-disposition-2026-12-19-provisioning-and-product-composition-answers'),
        page('19 Dec · Provisioning and product composition: disposition', 'context/architect-disposition-2026-12-19-provisioning-and-product-composition'),
        page('19 Dec · Clear Bearings: commission, as relayed', 'context/architect-commission-2026-12-19-clear-bearings'),
        page('19 Dec · jlink and Events macOS gating: direction, as relayed', 'context/architect-direction-2026-12-19-jlink-and-events-gating'),
        page('19 Dec · Implementing sessions: runbook, as relayed', 'context/architect-direction-2026-12-19-implementing-sessions'),
        page('19 Dec · Senses of "skill": answers', 'context/architect-answers-2026-12-19-senses-of-skill'),
        page('18 Dec · Landing confirmation: ruling', 'context/architect-ruling-2026-12-18-landing-confirmation'),
        page('18 Dec · Installer placement: ruling', 'context/architect-ruling-2026-12-18-installer-placement'),
        page('18 Dec · Native distribution: direction, as relayed', 'context/architect-direction-2026-12-18-native-distribution'),
        page('18 Dec · Reconciliation research: direction', 'context/architect-direction-2026-12-18-reconciliation-research'),
        page('18 Dec · Event Horizon: supplementary references', 'context/architect-direction-2026-12-18-event-horizon-established-patterns'),
        page('18 Dec · Event Horizon: reconciliation direction', 'context/architect-direction-2026-12-18-event-horizon-reconciliation'),
        page('18 Dec · Front Door: answers', 'context/architect-answers-2026-12-18-front-door'),
        page('18 Dec · Living Blueprint: commission and confirmation', 'context/architect-commission-2026-12-18-living-blueprint'),
        page('17 Dec · Event Horizon: executable lifecycles', 'context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles'),
        page('17 Dec · Event Horizon: intended architecture', 'context/architect-disposition-2026-12-17-event-horizon-intended-architecture'),
        page('17 Dec · Event Horizon: disposition', 'context/architect-disposition-2026-12-17-event-horizon'),
        page('16 Dec · ADR-0007 accepted', 'context/architect-acceptance-2026-12-16-adr-0007'),
        page("16 Dec · Saving Grace SG-6: the delegate's response", 'context/delegate-response-2026-12-16-saving-grace-sg6'),
        page('16 Dec · Saving Grace SG-6: reconciliation, as relayed', 'context/architect-direction-2026-12-16-saving-grace-sg6'),
        page('16 Dec · Bring Down the House: research closeout', 'context/architect-closeout-2026-12-16-bring-down-the-house'),
        page('16 Dec · Bring Down the House: correction to D-1', 'context/architect-correction-2026-12-16-bring-down-the-house-d1'),
        page('16 Dec · Bring Down the House: experimental extension', 'context/architect-direction-2026-12-16-bring-down-the-house-extension'),
        page('16 Dec · Native Kitty: disposition', 'context/architect-disposition-2026-12-16-native-kitty'),
        page('16 Dec · Native Kitty: commission', 'context/architect-direction-2026-12-16-operation-native-kitty'),
        page('16 Dec · Open Door: reconciliation direction', 'context/architect-direction-2026-12-16-open-door-reconciliation'),
        page('15 Dec · Open Door: commission', 'context/architect-direction-2026-12-15-operation-open-door'),
        page('14 Dec · Closeout decisions: First Contact and Parallax', 'context/architect-decisions-2026-12-14-first-contact-and-parallax-closeout'),
        page("14 Dec · Cartographer's Compass: conceptual agreements", 'context/architect-direction-2026-12-14-cartographers-compass'),
        page('14 Dec · Rulings on the roadmap and integration', 'context/architect-rulings-2026-12-14-roadmap-and-integration'),
        page('13 Dec · Confirmation of Option A', 'context/architect-confirmation-2026-12-13-option-a'),
        page('13 Dec · Proportionate review and corroboration', 'context/architect-definition-2026-12-13-proportionate-review-and-corroboration'),
        page('12 Dec · Rulings on B2 and B3', 'context/architect-rulings-2026-12-12-b2-b3'),
        page('12 Dec · Clarification on AI-assisted establishment', 'context/architect-clarification-2026-12-12-ai-assisted-establishment'),
        page('12 Dec · Revised rulings: afternoon sheet and E7 journeys', 'context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys'),
        page('12 Dec · Rulings on the afternoon decision sheet', 'context/architect-rulings-2026-12-12-afternoon-decision-sheet'),
        page('12 Dec · Knowledge, composition and judgement (transfer)', 'context/design-transfer-2026-12-12-knowledge-composition-and-delegated-judgement'),
        page('12 Dec · Recover the purpose (debrief)', 'context/operational-debrief-2026-12-12-recover-the-purpose'),
        page('12 Dec · Capability before integration (debrief)', 'context/design-debrief-2026-12-12-capability-before-integration'),
        page('12 Dec · Authorisation of Enlightened Kitty I-1', 'context/architect-authorisation-2026-12-12-enlightened-kitty-i1'),
        page('12 Dec · Rulings on intellectual representation', 'context/architect-rulings-2026-12-12-intellectual-representation'),
        page('12 Dec · Operation Enlightened Kitty commission', 'context/architect-direction-2026-12-12-operation-enlightened-kitty'),
        page('12 Dec · Rulings on applicable-environment semantics', 'context/architect-rulings-2026-12-12-applicable-environment-semantics'),
        page('12 Dec · Rulings on the release runway', 'context/architect-rulings-2026-12-12-release-runway'),
        page('12 Dec · Sense-making and Charter boundary', 'context/architect-direction-2026-12-12-sense-making-and-charter-boundary'),
        page('12 Dec · Answers to the First Assembly referral', 'context/architect-answers-2026-12-12-first-assembly'),
        page('11 Dec · Clear Deck disposition', 'context/architect-disposition-2026-12-11-clear-deck'),
        page('11 Dec · Answers to the Clear Deck referral', 'context/architect-answers-2026-12-11-clear-deck'),
        page('11 Dec · Operation Clear Deck commission', 'context/architect-direction-2026-12-11-clear-deck'),
        page('11 Dec · Hidden Treasure disposition', 'context/architect-disposition-2026-12-11-hidden-treasure'),
        page('11 Dec · Operation Hidden Treasure commission', 'context/architect-direction-2026-12-11-hidden-treasure'),
        page('11 Dec · Untangled Kitty baseline acceptance', 'context/architect-direction-2026-12-11-untangled-kitty-baseline'),
        page('11 Dec · Untangled Kitty acceptance material', 'context/untangled-kitty-acceptance-material-2026-12-11'),
        page('11 Dec · Historical Calcification', 'context/architect-direction-2026-12-11-historical-calcification'),
        page('11 Dec · Untangled Kitty reconciliation', 'context/architect-direction-2026-12-11-untangled-kitty-reconciliation'),
        page('11 Dec · OCDD methodology debrief', 'context/design-debrief-2026-12-11-ocdd'),
        page('11 Dec · OCDD supplementary commission', 'context/architect-direction-2026-12-11-ocdd'),
        page('11 Dec · Untangled Kitty design debrief', 'context/design-debrief-2026-12-11-untangled-kitty'),
        page('11 Dec · Untangled Kitty commission', 'context/architect-direction-2026-12-11-untangled-kitty'),
        page('9 Dec · Organisational domain debrief', 'context/architect-direction-2026-12-09-organisational-domain'),
        page('8 Dec · Charter Cartography commission', 'context/architect-direction-2026-12-08-charter-cartography'),
        page('8 Dec · Purpose before proxy', 'context/architect-direction-2026-12-08-purpose-before-proxy'),
        page('7 Dec · Site navigation', 'context/architect-direction-2026-12-07-navigation'),
        page('7 Dec · Independent Lives material', 'context/architect-notes-2026-12-07-independent-lives-supporting-material'),
        page('7 Dec · Cartography response', 'context/architect-response-2026-12-07-cartography-and-independent-lives'),
        page('7 Dec · Cartography clarification', 'context/architect-direction-2026-12-07-cartography-clarification'),
        page('7 Dec · Cartography handover', 'context/architect-direction-2026-12-07-operation-cartography'),
        page('5 Dec · Markers and personas', 'context/architect-confirmation-2026-12-05-markers-and-personas'),
        page('5 Dec · Ways of working ratified', 'context/architect-ratification-2026-12-05-ways-of-working'),
        page('5 Dec · Charter undertaking', 'context/architect-direction-2026-12-05-charter-undertaking'),
        page('4 Dec · Charter discussion answers', 'context/architect-interview-2026-12-04-wayfinder-charter'),
        page('3 Dec · Charter proposal', 'context/architect-direction-2026-12-03-charter-proposal'),
        page('1 Dec · ADR-0004 accepted', 'context/architect-acceptance-2026-12-01-adr-0004'),
        page('1 Dec · Wayfinder and Charter', 'context/architect-direction-2026-12-01-wayfinder-and-charter'),
        page('1 Dec · Status, naming, Charter', 'context/architect-interview-2026-12-01'),
        page('1 Dec · Final wording', 'context/architect-direction-2026-12-01-final-wording'),
        page('1 Dec · Principle, views, authorisation', 'context/architect-direction-2026-12-01-principle-views-authorisation'),
        page('1 Dec · Reconciliation', 'context/architect-direction-2026-12-01-reconciliation'),
        page('1 Dec · Coherence', 'context/architect-direction-2026-12-01-coherence'),
        page('1 Dec · Preparation to composition', 'context/architect-direction-2026-12-01-ecosystem-composition'),
        page('1 Dec · Core, Charter and Events', 'context/architect-direction-2026-12-01-core-adapts'),
        page('1 Dec · Research placement', 'context/architect-direction-2026-12-01-research-placement'),
        page('1 Dec · Design handbook brief', 'context/architect-brief-2026-12-01-design-handbook'),
        page('29 Nov · Closeout of preparation', 'context/architect-response-2026-11-29-closeout'),
        page('29 Nov · Strategic design response', 'context/architect-response-2026-11-29-strategic-design'),
      ]),
    ]),
  ]),

  // Listed, not generated: the pages carry `sidebar.order`, which would put the
  // hub last in a generated group.
  group('Design handbook', [
    overview('handbook'),
    page('Design from the problem', 'handbook/design-from-the-problem'),
    page('Reasoning and evidence', 'handbook/reasoning-and-evidence'),
    page('Distinctions to preserve', 'handbook/distinctions'),
    page('Approach and evolutionary assessment', 'handbook/evolutionary-assessment'),
    page('Failure patterns', 'handbook/failure-patterns'),
    page('Design sessions', 'handbook/design-sessions'),
    page('Bounded context canvas template', 'handbook/bounded-context-canvas-template'),
    page('Delegating to specialists', 'handbook/delegating-to-specialists'),
    page('Discover the capability before building it', 'handbook/discover-before-building'),
  ]),

  // One current direction, in reading order: the problem space first, then
  // the logical architecture with what must hold of it, then evidence, which
  // is not architecture. Bounded contexts are a view of ADR-0003 with no page
  // yet: none is established (logical architecture, "Semantic boundaries").
  // The subgroups follow the hubs docs/architecture/README.md and
  // docs/architecture/domain/README.md.
  group('Architecture', [
    overview('architecture'),
    group('Problem space: domain architecture', [
      overview('architecture/domain', 'Domain architecture'),
      group('The domains', [
        page('Strategic coordination', 'architecture/domain/strategic-coordination'),
        page('Operational coordination', 'architecture/domain/operational-coordination'),
        page('Organisational and accountability', 'architecture/domain/organisational-domain'),
        page('Charter domain', 'architecture/domain/charter-domain'),
        page('Knowledge, establishment and guidance', 'architecture/domain/knowledge-establishment-and-guidance'),
        page('Collaborative execution', 'architecture/domain/collaborative-execution'),
        page('Work context', 'architecture/domain/work-context'),
        page('Operational awareness', 'architecture/domain/operational-awareness'),
      ]),
      group('How work is coordinated', [
        page('Undertakings and coordination', 'architecture/domain/undertakings-and-coordination'),
        page('Work Packages, attempts and contributions', 'architecture/domain/work-packages-and-execution'),
        page('Contextual governance', 'architecture/domain/contextual-governance'),
        page('Operational history, evidence and decisions', 'architecture/domain/decisions-and-operational-history'),
        page('Placement, custody and recovery', 'architecture/domain/placement-and-lifetimes'),
        page('Qualities, invariants and guarantees', 'architecture/domain/guarantees'),
      ]),
      group('Views and scenarios', [
        page('Information ownership and worked collaborations', 'architecture/domain/information-ownership'),
        page('Capability view', 'architecture/domain/capabilities-and-realisations'),
        page('Collaboration view and catalogue', 'architecture/domain/collaboration-catalogue'),
        page('Collaborations around ways of working', 'architecture/domain/guidance-collaborations'),
        page('Representative scenarios', 'architecture/domain/scenarios'),
      ]),
    ]),
    group('Solution space: logical architecture', [
      page('Logical architecture', 'architecture/logical-architecture'),
      page('Ecosystem portfolio and stewardship', 'architecture/ecosystem-portfolio'),
      page('System context of Core (proposed)', 'architecture/system-context'),
      page('Guarantees and invariants (INV)', 'architecture/invariants'),
      page('Quality attributes (QA)', 'architecture/quality-attributes'),
      page('Acceptance scenarios (AS)', 'architecture/acceptance-scenarios'),
      page('Assurance and human governance', 'architecture/assurance'),
      page('Arrangement statements', 'architecture/arrangement-statements'),
      page('Candidate realisation', 'architecture/candidate-realisations'),
    ]),
    group('Evidence', [
      page('Implementation evidence', 'architecture/observed-implementation'),
      // The research collection is kept in the repository and is not published
      // on the site (the Architect's decision of 2026-12-01). This is the one
      // link to it; it is evidence, not architecture.
      external(
        'Research evidence (external, on GitHub)',
        'https://github.com/open-kitty/wayfinder/tree/main/docs/research/',
      ),
    ]),
  ]),

  // The design studio: candidate designs, each linked to its discussion.
  group('System Design', [
    overview('design'),
    page('Execution domain and undertaking custody', 'design/execution-domain-and-undertaking-custody'),
  ]),

  // Listed, not generated: the template is not a record, and the labels are short.
  group('Decision Records', [
    overview('adr'),
    page('ADR-0001 Authority and lifecycle', 'adr/0001-architectural-authority-and-knowledge-lifecycle'),
    page('ADR-0002 Founding logical architecture (withdrawn)', 'adr/0002-founding-logical-architecture'),
    page('ADR-0003 Scope, authority and views', 'adr/0003-wayfinder-scope-authority-and-views'),
    page('ADR-0004 Core adapts', 'adr/0004-core-adapts-to-the-intended-charter-and-events-contracts'),
    page('ADR-0005 Direction and authority over meanings', 'adr/0005-problem-space-direction-and-authority-over-meanings'),
    page('ADR-0006 Component contracts and semantic authority', 'adr/0006-component-contracts-and-semantic-authority'),
    page('ADR-0007 Core executes work and consumes governance', 'adr/0007-core-executes-work-and-consumes-established-governance'),
    page('ADR-0008 Coordination decides transitions; Events records (proposed)', 'adr/0008-operational-coordination-decides-transitions-and-events-records-them'),
    page('ADR-0009 Discover the capability before its software realisation', 'adr/0009-discover-the-operational-capability-before-its-software-realisation'),
    page('ADR-0010 A qualified JVM journey on every OS; native optional', 'adr/0010-a-qualified-jvm-journey-on-every-supported-os-native-distribution-optional'),
    page('ADR-0011 Product composition, provisioning and Core 4.0.0 (proposed)', 'adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary'),
  ]),

  group('Plans', [
    overview('plans'),
    group(
      'Direction and order of work',
      [
        page('Strategic direction', 'plans/strategic-direction'),
        page('Roadmap', 'plans/roadmap'),
        page('Charter dependencies', 'plans/charter-integration-dependencies'),
        page('Composition experiment', 'plans/composition-experiment'),
        page('Architectural elaboration', 'plans/architectural-elaboration'),
        page('Research programme', 'plans/research-programme'),
      ],
      { collapsed: false },
    ),
    group('Open questions', [
      page('Open decisions (the worklist)', 'plans/open-decisions'),
      page('Design session companion (1 to 7)', 'plans/design-sessions'),
      page('Discussion agenda (C1 to C8)', 'plans/discussion-agenda'),
      page('Rulings and uncertainties (C-01 to C-25)', 'plans/strategic-design-conflicts'),
    ]),
    // Listed, not generated: the order is the reading order of the folder's hub.
    group('Charter composition', [
      overview('plans/charter-composition'),
      page('Reconciliation', 'plans/charter-composition/reconciliation'),
      page('Terms and boundaries', 'plans/charter-composition/terms-and-boundaries'),
      page('Discovery and elicitation', 'plans/charter-composition/discovery-and-elicitation'),
      page('Scenarios', 'plans/charter-composition/scenarios'),
      page('Candidate guarantees', 'plans/charter-composition/candidate-guarantees'),
      page('Research correlation', 'plans/charter-composition/research-correlation'),
      page('What the interview showed', 'plans/charter-composition/interview-insights'),
      page('Participation and authority', 'plans/charter-composition/participation-and-authority'),
      page('Questions and approaches (CQ)', 'plans/charter-composition/questions-and-approaches'),
    ]),
    group('Records of how these pages were made', [
      page('Strategic design validation', 'plans/strategic-design-validation'),
      page('Elaboration inputs', 'plans/elaboration-inputs'),
    ]),
  ]),

  // Listed, not generated: a group generated from a folder inside this
  // hand-written sidebar cannot mark its overview.
  group('Operations', [
    overview('operations'),
    page('Repository governance', 'operations/repository-governance'),
    page('Ways of working', 'operations/ways-of-working'),
    page('Design discussions and page comments', 'operations/design-discussions'),
  ]),

  // Newest first. A new entry goes directly under the overview.
  group('Changelog', [
    overview('changelog'),
    page('2027-01-01 Which documents go through custody', 'changelog/2027-01-01-governance-documents-through-custody'),
    page("2027-01-01 A repository's external identifier", 'changelog/2027-01-01-repository-external-identifier'),
    page('2027-01-01 Custody service: who starts it', 'changelog/2027-01-01-custody-service-lifecycle'),
    page('2026-12-31 Alignment pass; information principle', 'changelog/2026-12-31-alignment-pass-and-information-principle'),
    page('2026-12-30 Definition-driven execution: 17 runs', 'changelog/2026-12-30-definition-driven-execution-demonstration'),
    page('2026-12-30 Operation Groundhog Day: research added', 'changelog/2026-12-30-operation-groundhog-day'),
    page('2026-12-30 Execution-service direction reconciled', 'changelog/2026-12-30-execution-service-direction'),
    page('2026-12-29 Engineering handover reconciled', 'changelog/2026-12-29-engineering-handover-reconciled'),
    page('2026-12-28 Assurance costs and constraint-aware delivery', 'changelog/2026-12-28-constraint-aware-delivery'),
    page('2026-12-28 Core S1b-α questions reconciled', 'changelog/2026-12-28-core-s1b-alpha-questions'),
    page('2026-12-28 Events 13.0.0 evidence recorded', 'changelog/2026-12-28-events-13-evidence'),
    page('2026-12-28 Design article refined to the research', 'changelog/2026-12-28-design-article-refined'),
    page('2026-12-28 System Design section and design discussions', 'changelog/2026-12-28-system-design-section'),
    page('2026-12-28 Operation Left Luggage research', 'changelog/2026-12-28-operation-left-luggage'),
    page('2026-12-28 Curation pass: approvals', 'changelog/2026-12-28-curation-approvals'),
    page('2026-12-28 Curation pass: small fixes', 'changelog/2026-12-28-curation-pass'),
    page('2026-12-28 Doc Kitty 0.10.0 and page comments', 'changelog/2026-12-28-doc-kitty-0-10-0-page-comments'),
    page('2026-12-27 Kitty Variation home correction recorded', 'changelog/2026-12-27-kitty-variation-home-correction'),
    page('2026-12-27 Labels follow the six-tracker conventions', 'changelog/2026-12-27-labels-six-tracker-conventions'),
    page('2026-12-27 EUPL relicensing decisions recorded', 'changelog/2026-12-27-eupl-licensing-decisions'),
    page('2026-12-26 Doc Kitty 0.9.1 and the Open Kitty theme', 'changelog/2026-12-26-doc-kitty-0-9-1-open-kitty-theme'),
    page('2026-12-26 Delivery and preservation principles', 'changelog/2026-12-26-delivery-and-preservation'),
    page('2026-12-26 Events full cut recorded', 'changelog/2026-12-26-events-full-cut'),
    page('2026-12-26 spec-kitty organisation references retired', 'changelog/2026-12-26-spec-kitty-org-references-retired'),
    page('2026-12-26 Operation Open Reach landed', 'changelog/2026-12-26-operation-open-reach-landed'),
    page('2026-12-26 Operation Ghost Town recorded', 'changelog/2026-12-26-ghost-town'),
    page('2026-12-25 System context proposed; product lines retired', 'changelog/2026-12-25-system-context-reconciliation'),
    page('2026-12-25 Events write contract recorded', 'changelog/2026-12-25-events-write-contract'),
    page('2026-12-25 Architectural affordances recorded', 'changelog/2026-12-25-architectural-affordances'),
    page('2026-12-25 Events persistence and checkout independence', 'changelog/2026-12-25-events-persistence-and-checkout-independence'),
    page('2026-12-25 Events persistence and continuity recorded', 'changelog/2026-12-25-events-persistence-and-continuity'),
    page('2026-12-25 Ecosystem evaluation incorporated', 'changelog/2026-12-25-ecosystem-evaluation'),
    page('2026-12-25 Events reads and storage boundary recorded', 'changelog/2026-12-25-events-reads-and-storage-boundary'),
    page('2026-12-25 Undertaking progression reconciled', 'changelog/2026-12-25-undertaking-progression-reconciled'),
    page('2026-12-25 Events ledger rulings recorded', 'changelog/2026-12-25-events-ledger-rulings'),
    page('2026-12-25 macOS: departure from ADR-0010 raised', 'changelog/2026-12-25-macos-expected-not-qualified'),
    page('2026-12-25 orchestrator-api withdrawal: recorded and approved', 'changelog/2026-12-25-orchestrator-api-withdrawal'),
    page('2026-12-24 Events 13: answers recorded', 'changelog/2026-12-24-events-13-answers'),
    page('2026-12-24 Operation Front Door II', 'changelog/2026-12-24-operation-front-door-ii'),
    page('2026-12-23 Afterimage: dispositions recorded', 'changelog/2026-12-23-afterimage-dispositions'),
    page('2026-12-23 Operation Afterimage', 'changelog/2026-12-23-operation-afterimage'),
    page('2026-12-22 Common Ground: decision solicitation', 'changelog/2026-12-22-common-ground-decision-solicitation'),
    page('2026-12-22 After Ancestral Debt: catalogue and record', 'changelog/2026-12-22-ancestral-debt-follow-up'),
    page('2026-12-22 Operation Ancestral Debt', 'changelog/2026-12-22-operation-ancestral-debt'),
    page('2026-12-22 Clockwork follow-up', 'changelog/2026-12-22-operation-clockwork-follow-up'),
    page('2026-12-22 Shared label taxonomy', 'changelog/2026-12-22-shared-label-taxonomy'),
    page('2026-12-22 Crossroads: worklist homes', 'changelog/2026-12-22-crossroads-worklist-homes'),
    page('2026-12-22 Crossroads curated', 'changelog/2026-12-22-crossroads-curation'),
    page('2026-12-21 Operation Crossroads', 'changelog/2026-12-21-operation-crossroads'),
    page('2026-12-21 Doc Kitty 0.9.0', 'changelog/2026-12-21-doc-kitty-0-9-0'),
    page('2026-12-21 Operation Clockwork: working files kept', 'changelog/2026-12-21-operation-clockwork-working-files'),
    page('2026-12-21 Definitions, trust and API reconciled', 'changelog/2026-12-21-definition-continuity-execution-trust-api'),
    page('2026-12-21 Common Ground research catalogue', 'changelog/2026-12-21-common-ground-catalogue'),
    page('2026-12-21 Unavailable provider: transitional', 'changelog/2026-12-21-unavailable-provider-transitional'),
    page('2026-12-21 Keystone reconciled', 'changelog/2026-12-21-keystone-reconciliation'),
    page('2026-12-21 Keystone gap rulings', 'changelog/2026-12-21-keystone-gap-rulings'),
    page('2026-12-20 Keystone Q1 to Q4', 'changelog/2026-12-20-keystone-q1-q4'),
    page('2026-12-20 Keystone D1 to D9', 'changelog/2026-12-20-keystone-d1-d4'),
    page('2026-12-20 Keystone × Clockwork handover', 'changelog/2026-12-20-keystone-clockwork-handover'),
    page('2026-12-20 Operation Clockwork: archaeology debrief', 'changelog/2026-12-20-operation-clockwork-archaeology-debrief'),
    page('2026-12-20 Clockwork reconciliation applied', 'changelog/2026-12-20-clockwork-reconciliation-applied'),
    page('2026-12-20 Clockwork reconciliation: proposals', 'changelog/2026-12-20-clockwork-reconciliation'),
    page('2026-12-20 G-11 dispositions', 'changelog/2026-12-20-g11-dispositions'),
    page('2026-12-20 Last two release statements', 'changelog/2026-12-20-deferred-release-statements'),
    page('2026-12-20 Operation Clockwork: archaeology', 'changelog/2026-12-20-operation-clockwork-archaeology'),
    page('2026-12-20 Clockwork Q5 answer recorded', 'changelog/2026-12-20-clockwork-q5-answer'),
    page('2026-12-20 Rulings on outstanding decisions recorded', 'changelog/2026-12-20-rulings-on-outstanding-decisions'),
    page('2026-12-20 Operation Clockwork: answers', 'changelog/2026-12-20-operation-clockwork-answers'),
    page('2026-12-20 Two release statements pointed at A2', 'changelog/2026-12-20-release-descriptions-pointed-at-a2'),
    page('2026-12-20 Operation Clockwork', 'changelog/2026-12-20-operation-clockwork'),
    page('2026-12-20 Front Door reach', 'changelog/2026-12-20-front-door-reach'),
    page('2026-12-20 Release conditions 1 and 4: research', 'changelog/2026-12-20-release-conditions-1-and-4'),
    page('2026-12-20 Operation Canary research', 'changelog/2026-12-20-operation-canary'),
    page('2026-12-20 Operation Forward Bearings', 'changelog/2026-12-20-operation-forward-bearings'),
    page('2026-12-20 Roadmap corrections after RC9', 'changelog/2026-12-20-roadmap-corrective-rc9'),
    page('2026-12-19 Operation Open Reach research', 'changelog/2026-12-19-operation-open-reach'),
    page('2026-12-19 Establishing governance with a team', 'changelog/2026-12-19-establishment-by-interview'),
    page('2026-12-19 Provisioning and product composition', 'changelog/2026-12-19-provisioning-and-product-composition'),
    page('2026-12-19 Landing confirmation ruling recorded', 'changelog/2026-12-19-landing-confirmation-ruling'),
    page('2026-12-19 Clear Bearings: open decisions', 'changelog/2026-12-19-clear-bearings-register-reconciliation'),
    page('2026-12-19 Standing practice research', 'changelog/2026-12-19-standing-practice'),
    page('2026-12-19 The senses of skill', 'changelog/2026-12-19-senses-of-skill'),
    page('2026-12-19 Native distribution direction', 'changelog/2026-12-19-native-distribution-direction'),
    page('2026-12-19 Reconciliation event research', 'changelog/2026-12-19-reconciliation-event-research'),
    page('2026-12-19 Native distribution research', 'changelog/2026-12-19-native-distribution-research'),
    page('2026-12-19 Release build margin', 'changelog/2026-12-19-release-build-margin'),
    page('2026-12-19 Front Door: concluded', 'changelog/2026-12-19-front-door-conclusion'),
    page('2026-12-18 Event Horizon reconciliation', 'changelog/2026-12-18-event-horizon-reconciliation'),
    page('2026-12-18 Front Door: trials and referrals', 'changelog/2026-12-18-front-door-trials'),
    page('2026-12-18 Operation Living Blueprint', 'changelog/2026-12-18-operation-living-blueprint'),
    page('2026-12-18 Operation False Dawn', 'changelog/2026-12-18-operation-false-dawn'),
    page('2026-12-18 Event Horizon: guards note', 'changelog/2026-12-18-event-horizon-guards-note'),
    page('2026-12-17 Governance responsibility transfer', 'changelog/2026-12-17-governance-responsibility-transfer'),
    page('2026-12-17 Ways of working amended; Spec Kitty set-up', 'changelog/2026-12-17-ways-of-working-and-spec-kitty'),
    page('2026-12-17 Operation Front Door', 'changelog/2026-12-17-operation-front-door'),
    page('2026-12-17 Event Horizon: intended architecture', 'changelog/2026-12-17-event-horizon-intended-architecture'),
    page('2026-12-17 Standing orientation', 'changelog/2026-12-17-standing-orientation'),
    page('2026-12-17 Operation Event Horizon', 'changelog/2026-12-17-operation-event-horizon'),
    page('2026-12-17 First Contact write rule', 'changelog/2026-12-17-first-contact-write-rule'),
    page('2026-12-17 Operation Open Channel', 'changelog/2026-12-17-operation-open-channel'),
    page('2026-12-17 Operation Loose Ends', 'changelog/2026-12-17-operation-loose-ends'),
    page('2026-12-16 Saving Grace SG-6: reconciliation', 'changelog/2026-12-16-saving-grace-sg6-reconciliation'),
    page('2026-12-16 Operation Bring Down the House', 'changelog/2026-12-16-operation-bring-down-the-house'),
    page('2026-12-16 Operation Native Kitty', 'changelog/2026-12-16-operation-native-kitty'),
    page('2026-12-16 Repositories moved to open-kitty', 'changelog/2026-12-16-open-kitty-org-move'),
    page("2026-12-14 Cartographer's Compass", 'changelog/2026-12-14-cartographers-compass'),
    page('2026-12-14 Adviser designations replaced', 'changelog/2026-12-14-designations-and-drawbridge'),
    page('2026-12-14 Roadmap reconciled', 'changelog/2026-12-14-roadmap-reconciled'),
    page('2026-12-13 Confirmation of Option A', 'changelog/2026-12-13-option-a-confirmation'),
    page('2026-12-13 Reconciliation with the Evolutionary Bridge research', 'changelog/2026-12-13-clear-bearings-reconciliation'),
    page('2026-12-13 Proportionate review and corroboration', 'changelog/2026-12-13-proportionate-review-and-corroboration'),
    page('2026-12-13 Verified on active pages', 'changelog/2026-12-13-verified-on-active-pages'),
    page('2026-12-13 Doc Kitty 0.8.0', 'changelog/2026-12-13-doc-kitty-0-8-0'),
    page('2026-12-12 Rulings on B2 and B3', 'changelog/2026-12-12-rulings-b2-b3'),
    page('2026-12-12 Dispatcher habits', 'changelog/2026-12-12-dispatcher-habits'),
    page('2026-12-12 Clarification on AI-assisted establishment', 'changelog/2026-12-12-ai-assisted-establishment'),
    page('2026-12-12 Knowledge, establishment and guidance', 'changelog/2026-12-12-knowledge-establishment-and-guidance'),
    page('2026-12-12 Rulings on the afternoon decision sheet', 'changelog/2026-12-12-afternoon-decision-sheet'),
    page('2026-12-12 Enlightened Kitty rulings and authorisation', 'changelog/2026-12-12-rulings-enlightened-kitty'),
    page('2026-12-12 Sense-making and Charter boundary', 'changelog/2026-12-12-sense-making-and-charter-boundary'),
    page('2026-12-12 Operation First Assembly', 'changelog/2026-12-12-operation-first-assembly'),
    page('2026-12-11 Operation Clear Deck', 'changelog/2026-12-11-operation-clear-deck'),
    page('2026-12-11 Operation Hidden Treasure', 'changelog/2026-12-11-operation-hidden-treasure'),
    page('2026-12-11 Operation Untangled Kitty and OCDD', 'changelog/2026-12-11-untangled-kitty-and-ocdd'),
    page('2026-12-10 Purpose before proxy in the pack', 'changelog/2026-12-10-directive-056'),
    page('2026-12-09 Independent Lives write-up', 'changelog/2026-12-09-independent-lives-write-up'),
    page('2026-12-09 Organisational domain', 'changelog/2026-12-09-organisational-domain'),
    page('2026-12-08 Operation Crime Scene', 'changelog/2026-12-08-operation-crime-scene'),
    page('2026-12-08 Charter Cartography', 'changelog/2026-12-08-charter-cartography'),
    page('2026-12-08 Purpose before proxy', 'changelog/2026-12-08-purpose-before-proxy'),
    page('2026-12-07 Site navigation', 'changelog/2026-12-07-site-navigation'),
    page('2026-12-07 Domain architecture', 'changelog/2026-12-07-domain-architecture'),
    page('2026-12-03 Charter proposal and composition', 'changelog/2026-12-03-charter-proposal-and-composition'),
    page('2026-12-01 Strategic direction', 'changelog/2026-12-01-strategic-direction'),
    page('2026-12-01 Design handbook', 'changelog/2026-12-01-design-handbook'),
    page('2026-11-29 Strategic domain design', 'changelog/2026-11-29-strategic-domain-design'),
    page('2026-11-29 Publication', 'changelog/2026-11-29-publication'),
    page('2026-11-29 Architectural inception', 'changelog/2026-11-29-architectural-inception'),
  ]),
];

/**
 * Route middleware for Starlight, registered in ../astro.config.mjs. The
 * "previous" and "next" links at the foot of a page follow the sidebar. Two
 * things about this sidebar would mislead a reader there, and this corrects
 * both. Links a page sets for itself are left alone.
 *
 *   - The sidebar holds an external link. The page before it would send its
 *     reader off the site, and the reading order would stop there. A previous
 *     or next link that is external is replaced by the nearest page in the
 *     same direction.
 *   - A group's overview is labelled 'Overview', or by its own short name.
 *     At the foot of a page that says little, so the link shows the name of
 *     the group, which is also what the sidebar shows for it.
 *
 * @param {{ locals: { starlightRoute: any } }} context
 */
export function onRequest(context) {
  const route = context.locals.starlightRoute;
  const isExternal = (/** @type {any} */ link) => /^[a-z][a-z0-9+.-]*:/i.test(link.href) || link.href.startsWith('//');
  /** @type {{ link: any, groupLabel: string | undefined }[]} */
  const links = [];
  const collect = (/** @type {any[]} */ entries, /** @type {string | undefined} */ groupLabel) => {
    for (const entry of entries) {
      if (entry.type === 'link') links.push({ link: entry, groupLabel });
      else if (entry.type === 'group') collect(entry.entries, entry.label);
    }
  };
  collect(route.sidebar, undefined);
  const at = links.findIndex(({ link }) => link.isCurrent);
  if (at === -1) return;
  const pages = (/** @type {typeof links} */ list) => list.filter(({ link }) => !isExternal(link));
  const named = (/** @type {typeof links[number] | undefined} */ found) =>
    found && found.groupLabel && (found.link.label === 'Overview' || 'data-dk-group-index' in (found.link.attrs ?? {}))
      ? { ...found.link, label: found.groupLabel }
      : found?.link;
  const fix = (/** @type {'prev' | 'next'} */ side, /** @type {typeof links[number] | undefined} */ neighbour, /** @type {typeof links} */ beyond) => {
    const shown = route.pagination[side];
    // Only a link that follows the sidebar is touched: one a page set for itself differs from its neighbour.
    if (!shown || !neighbour || shown.href !== neighbour.link.href) return;
    route.pagination[side] = named(isExternal(shown) ? pages(beyond)[0] : neighbour);
  };
  fix('prev', links[at - 1], links.slice(0, Math.max(at - 1, 0)).reverse());
  fix('next', links[at + 1], links.slice(at + 2));
}
