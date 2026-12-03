# Batch (worked examples)

> Fictional examples for "Fieldnote" (product code `FN`), an invented app for
> field maintenance technicians. Names, figures and dates are made up.

## 1. Batch plan from PRD requirements R1-R4

**Project:** FN · **Source:** PRD R1-R4 · **Duplicate check:** none found
(searched "offline", "sync", "photo")

### Epics (1)
| Title | Parent initiative | Assignee | Priority | Type | Phase | Summary |
|---|---|---|---|---|---|---|
| [FN] Offline reporting | FN-1 Fieldnote | Sam Lee | High - pilot milestone | FUNCTIONAL | BUILD (proposed) | Report from sites with no network |

### Stories (4)
| Title | Kind | Epic | Type label | Priority | SP | Assignee | Sprint |
|---|---|---|---|---|---|---|---|
| [FN] Front - Save a visit report without network | F | new epic | BUILD | High | 3 | Alex Martin | Sprint 12 (deadline 15/03) |
| [FN] Back - Sync pending reports automatically | F | new epic | BUILD | High | 3 | Alex Martin | to set in sprint planning |
| [FN] Front - Attach photos taken offline | F | new epic | BUILD | Low - deliberate, not dated | 3 | to set in sprint planning | backlog |
| [FN] Infra - Encrypt local report storage | NF | new epic | BUILD | High - prerequisite of offline save | 2 | Sam Lee | Sprint 12 |

Converted: the input line "Task: encryption" became the non-functional story
above. **Sprint candidates** (Sprint 12 ends 08/03, confirmed): the first and
last stories (pilot on 15/03, within sprint end + 1 week).

**Order:** epic → 4 stories → link "Encrypt local report storage" blocks
"Save a visit report without network" → sprint.

## 2. Compliance audit (the user's open tickets)

| Key | Type | Status | Missing | Proposed fix |
|---|---|---|---|---|
| FN-52 | Story | To Do | Type label | BUILD (proposed) |
| FN-53 | Story | In Progress | Epic; priority Low in current sprint | FN-12 Offline reporting · High (proposed) |
| FN-30 | Epic | In Progress | Phase label | RUN (proposed) |
| FN-38 | Story | To Do | Sprint 11 leftover, no SP | Sprint 12 or backlog? · 2 SP (proposed) |
| FN-40 | Task | To Do | Wrong type, title off-format | Story `[FN] Infra - Rotate the API keys of the sync service` (NF, RUN) |
| FN-41 | Story | On Hold | Blocker FN-39 is closed | Comment: can restart; status unchanged |

**Apply these fixes? (yes / edit / no)**
