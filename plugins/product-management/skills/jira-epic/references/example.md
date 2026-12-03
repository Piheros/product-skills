# Epic (worked example)

> Fictional example for "Fieldnote" (product code `FN`), an invented app for
> field maintenance technicians. Names, figures and dates are made up.

- **Title:** `[FN] Offline reporting`
- **Parent:** FN-1 Fieldnote (initiative) · **Assignee:** Sam Lee ·
  **Priority:** High - needed for the pilot milestone · **Labels:**
  `FUNCTIONAL`, `BUILD`

```markdown
## Stake
9.2% of visit reports are submitted more than 4 h late, mainly because
technicians have no network on site (PRD, interviews U1-U8). Late reports
delay invoicing and customer follow-up.

## Goal
Technicians complete and submit every report from the site, with or without
network: late report rate under 1% (K2) by the end of Q2.

## Scope
**In:** offline save, automatic sync, offline photos, sync conflict message.
**Out:** offline customer history; editing submitted reports
([FN-51](https://<site>.atlassian.net/browse/FN-51)).

## Planned breakdown
- [FN] Front - Save a visit report without network
- [FN] Back - Sync pending reports automatically
- [FN] Front - Attach photos taken offline
- [FN] Front - Show sync conflicts to the technician
- [FN] Infra - Encrypt local report storage

## Done when
- [ ] A report can be completed and saved in airplane mode
- [ ] Pending reports sync without user action within 60 s of reconnecting
- [ ] A 50-technician beta shows a sync success rate above 99.5%

Product: J2, UC1 · KPIs: K2 · Designs: "Report - offline states"
```

**Why `FUNCTIONAL` / `BUILD`:** the final deliverable is visible to
technicians, and the scope is framed (success criteria agreed), so the work
is building and evaluating until release.
