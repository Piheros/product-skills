# PRD quality checklist

Use before sharing a PRD. Every "no" becomes an open question or an edit.

## Problem
- [ ] The problem is stated from the user's point of view, not as a solution.
- [ ] The affected users are named (persona IDs) and sized.
- [ ] Every claim is labeled *Sourced* (with source and date) or *Hypothesis*.

## Goals
- [ ] Each goal has a KPI with baseline, target and date.
- [ ] Non-goals are explicit.
- [ ] At least one guardrail metric protects against side effects.

## Requirements
- [ ] Requirements have stable IDs and a priority (Must / Should / Could).
- [ ] Each Must has testable acceptance criteria (Given / When / Then).
- [ ] Each requirement passed the drop / reuse / configure / build check.
- [ ] Requirements describe behavior, not implementation.
- [ ] Error, empty and edge cases are covered.
- [ ] Non-functional needs are covered: performance, accessibility, privacy,
      security, analytics.

## Delivery
- [ ] Dependencies, risks and open questions each have an owner.
- [ ] Rollout and rollback are described.
- [ ] Nothing is invented: unknowns are marked "TBC".

## Readability
- [ ] The summary fits in five lines and a stakeholder can decide from it.
- [ ] The document can be read in under 10 minutes; details are in appendices.
