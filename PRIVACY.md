# Privacy policy

This policy covers Product Lifecycle Skills (`piheros-product-skills`), a
plugin for Claude published by Pierre Pavlovic. Last updated: 23 December 2026.

## In short

The plugin contains only text instructions. It has no server, no analytics and
no tracking. **The author receives none of your data.**

## What the skills can read

Skills work on what you give Claude: interview notes, briefs, files in your
project, and content from tools you connect, such as Jira tickets, Confluence
pages or Figma files. This content can include personal data, such as names.
The research skills ask Claude to leave out names and personal details, for
example by replacing participants with codes like U1.

## What is stored, and where

- Deliverables and shared context are saved in your own project, in a
  `product/` folder.
- Your team's Jira conventions are saved in a `jira-team.json` file, in the
  plugin's data folder on your side or in `product/`.

These files stay until you delete them. The author has no access to them and
keeps no copy.

## What can leave your project

- **Jira, Confluence and Figma:** through your own connectors, and written
  only after you approve the change.
- **Web research:** `competitive-analysis` looks up public sources, so search
  terms go to the search tool Claude uses.
- **Web applications:** `jira-uat-tester` and `prototype-to-video` interact with
  the site you choose. Test screenshots can be attached to your Jira tickets.
- **Deployment:** `prototype` deploys only if you approve the destination.

Those services, and Claude itself, apply their own privacy policies. See
[Anthropic's privacy policy](https://www.anthropic.com/legal/privacy).

## Children

The plugin is made for professionals and is not intended for people under 18.

## Questions and changes

Ask a question by opening an
[issue](https://github.com/Piheros/product-skills/issues); issues are public,
so leave out personal data. Changes to this policy are visible in the history
of this file.
