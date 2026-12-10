# product-management

Twenty-three Claude skills, plus an entry skill, for product managers covering the product
development lifecycle: discovery (user interviews, process mapping, personas,
journeys, competitive analysis, feature benchmarks), definition (BRDs, PRDs,
prioritization, roadmaps, OKRs, scoping decks, documentation), delivery (Jira
epics, stories, bugs, estimate reviews, batches and acceptance testing), launch (release notes) and
iteration (measurement reports).

The plugin loads `using-product-skills` when a session starts (a
`SessionStart` hook): Claude picks the right skill for a product request and
suggests the next one of the workflow. `product-lifecycle` keeps a shared
`product/product.yaml` in your project. Figma, prototype and video
skills live in the `design` plugin.

Jira and Confluence skills need an Atlassian connector, and slide skills need Python 3.10+ with `python-pptx`. See the
[repository README](../../README.md) for the full skill list.

## Install

```text
/plugin marketplace add Piheros/product-skills
/plugin install product-management@product-skills
```

See the [repository README](../../README.md) for other ways to install single skills.
