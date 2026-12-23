# Feature benchmark: offline sync status (worked example, extract)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

| Aspect | Pattern A (email app) | Pattern B (notes app) | Pattern C (field forms app) | Guidance |
|---|---|---|---|---|
| Status shown | "Outbox" folder | Small cloud icon | Banner "3 items waiting" | Make status visible (H1) |
| Retry | Automatic | Automatic | Manual button | Automatic + manual fallback |
| Conflict | Not applicable | Keeps both copies | Error message | Never lose user data |

Labels: all three observed in public apps on 2026-11-18 (observation).

**Recommendation:** adapt Pattern C (banner) + automatic retry from A;
keep both copies on conflict as in B.
