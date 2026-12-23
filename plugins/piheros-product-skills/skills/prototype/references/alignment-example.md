# Design alignment mapping (worked example)

> Fictional example for "Fieldnote", an invented app for field maintenance
> technicians. Names, figures and dates are made up.

**Source:** Fieldnote prototype (React) · **Target:** team's token file

| Prototype element | Target | Match | Change |
|---|---|---|---|
| `#2563eb` buttons | `color.action.primary` | Partial | Replace hard-coded color |
| 14 px body text | `font-body-medium` (16 px) | No | Increase, check layouts |
| Custom status pill | `Badge` component | Yes | Swap component |
| Offline banner | none | Missing | Ask designer; keep neutral |

**Needs approval:** body text change wraps two list items on small phones.
