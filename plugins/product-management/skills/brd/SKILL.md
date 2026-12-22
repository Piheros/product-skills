---
name: brd
description: "Challenge a product idea before building it, or write or review a business requirements document (BRD): use cases, as-is and to-be processes, human control points, data needs, proof-of-concept criteria, risks and sign-off. Use when asked whether an idea is worth building, for a BRD, a business case for a use case (including AI), or a use case submission."
---

# Business requirements document

A BRD answers "should we do this, and what must be true for the business?"
before the PRD details the product. Use it to submit or approve a use case,
especially one involving AI, automation or several systems.

## Challenge mode

Use it when the user has an idea or a solution but the need is not proven,
or asks "is this worth building?". Also offer it, in one line, before a BRD
whose problem has no evidence. If the user declines, write the BRD.

Read the context first, then ask **in one message** only the questions it
does not answer:

1. **Pain:** who had this problem recently, and what happened? One real
   case, not a typical user.
2. **Today:** how do they cope now, and what does it cost them?
3. **Stakes:** who loses what if nothing is done for six months?
4. **Why still open:** why has nobody solved it yet, here or elsewhere?
5. **Smallest proof:** what is the smallest version, or a test without
   building, that would show the idea works?
6. **Stop signal:** which result would make you drop it?

Push back once on a vague answer ("everyone", "it would be useful"), then
record it as a hypothesis. State the premises that carry the idea, and which
have evidence. Compare two or three options, always including "do nothing"
and a version without development. Follow `references/challenge-template.md`
and end with one recommendation: **go**, **narrow**, **learn first** or
**drop**, with the reason and the cheapest next step. The user decides.

Write `product/definition/challenge-<idea>.md`. After a "go" or "narrow",
the answers fill sections 2, 3 and 9 of the BRD.

## Write or review a BRD

Read the brief and existing context (`product/product.yaml`, process maps,
personas, KPIs, interviews). Ask for the decision the BRD supports, the
approvers and the target phase (submission, experiment, approval). Never
invent figures, owners, systems, volumes or dates: mark them "TBC".

Follow `references/template.md`. The sections are:

1. **Header**: use case ID, title, status, version, owners, last update.
2. **Context recap**: problem statement, primary KPI with baseline and
   target, confirmed scope and confirmed out of scope.
3. **Use cases**: ID, priority (P0, P1, later phase), description, trigger,
   functionality type (extraction, rules, generative AI, integration,
   interface, configuration).
4. **As-is process**: steps, actor or system, input to output, pain point.
   Reuse `process-mapping` output when it exists.
5. **To-be process**: steps, actor or system, automation or AI role, and a
   **human control point** for each step; system flow narrative, escalation
   protocol, fallback and rollback.
6. **Features and prioritization**: priority, capability and measurable
   acceptance criteria (accuracy, time, coverage).
7. **Data requirements**: source, type and format, owner, availability,
   personal data and legal basis, volume, history needed, quality issues.
8. **Technical architecture**: components, integrations, hosting, security,
   model choice when AI is involved; keep it at decision level.
9. **Proof-of-concept success definition**: hypothesis, scope, success and
   failure criteria, go / no-go owners, duration.
10. **Risks**: category, probability, impact, mitigation, level.
11. **Open questions** with owner and due date.
12. **Milestones**: phase, timeline, scope, go / no-go criteria.
13. **Sign-off**: roles, decision, date.

Label every figure as sourced or hypothesis. For AI steps, state what the
model decides, what a person validates, the confidence threshold that
triggers review, and what happens when the AI is unavailable. Flag personal
data and the need for a privacy or legal review; do not give legal advice.

In review mode, check the document against `references/quality-checklist.md`
and propose concrete edits. Write `product/definition/brd-<use-case>.md` in
the user's project unless another destination is requested. Suggest `prd`
for the product detail, `kpi` for unclear metrics and
`rice-prioritization` when several use cases compete.

## Gotchas

Known failure points for this skill. Check them before presenting the
result, and add a line here whenever a new one shows up.

- Plausible figures, volumes, owners or systems. Anything not supplied is "TBC".
- An AI step without a human control point, a confidence threshold or a fallback.
- Drifting into PRD-level feature detail.
- Legal advice on personal data, instead of flagging the privacy or legal review.

## Excuses to refuse

Reasons that sound sensible for skipping a step, and the answer to give.

| Excuse | Answer |
|---|---|
| "The sponsor has already decided." | Then the challenge serves the scope: note the decision, and still name the premises without evidence. |
| "Everyone needs this." | Ask for one person and one recent case. No case means it is a hypothesis. |
| "The figures will come during the experiment." | Write "TBC" with who provides them and when, and set the success threshold before the experiment starts. |
| "The AI is reliable enough, no human check is needed." | Name the person who validates and the confidence threshold, or have an approver accept the risk in writing. |

## Product context

This skill is one link in a chain that shares `product/product.yaml` in the
user's project (see `product-lifecycle`).

- **Reads:** `pain_points`, `personas`, `insights`, `metrics`, process map.
- **Writes:** `product/definition/brd-<use-case>.md`, or `product/definition/challenge-<idea>.md`.
- **Updates in `product.yaml`:** `use_cases` (`UC` IDs, priority, status); and adds its output under `artifacts.brd`.
- **Feeds:** `prd`, `rice-prioritization`, `kpi`.

If `product/product.yaml` exists, read it first and reuse its IDs instead of
asking again. Update only the keys above, keep stable IDs, never renumber or
delete other entries, show the change before writing, and validate the YAML.
If it does not exist, work standalone and offer to create it with
`product-lifecycle` at the end.

## Next step

**Workflow:** Definition (step 1 of 6). All workflows: `using-product-skills`.

When the deliverable is approved, suggest the next skill in one line,
with the IDs, keys or files it will reuse, and start it only after the
user agrees. If it is not installed, name it and its plugin, then stop.

- **Default:** `prd` to write the product requirements of the use case.
- **If several use cases compete:** `rice-prioritization` to rank them first.
- **After a challenge that ends in "learn first":** `user-interviews` to get the missing evidence.
- **To measure the business value:** `kpi` (`data` plugin).

## References

- `references/example.md`: worked example on a fictional product, showing the expected level of detail
- `references/quality-checklist.md`: criteria to check the output against before presenting it
- `references/sources.md`: established frameworks and public references behind this skill
- `references/challenge-template.md`: structure of the challenge note, with a short example
- `references/template.md`: structure of the output

Follow the template, match the example's level of detail, and run the
quality checklist before presenting results; list any unchecked item as an
open point. Use `sources.md` when the user asks why a method is used.
