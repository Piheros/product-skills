# UX heuristic review (worked example, extract)

> Fictional example for "Fieldnote", an invented app for field technicians.

| ID | Screen / step | Heuristic | Evidence | Sev. | Recommendation |
|---|---|---|---|---|---|
| UX1 | Report form, save offline | H1 Visibility of system status | After "Save" with no network, a spinner turns for 30 s then disappears; no message | 4 | Show "Saved on this phone, will sync automatically" and a status badge |
| UX2 | Report form | H5 Error prevention | "Work done" is required but only flagged after submit | 2 | Mark required fields upfront; validate inline |
| UX3 | Photo picker | H3 User control | No way to remove a photo once added | 3 | Add remove with undo |
| UX4 | Visit list | Accessibility, target size | Call button 28x28 px | 2 | At least 44x44 px |

**Quick wins:** UX2, UX4. **Needs user testing:** whether technicians want
sync to happen only on Wi-Fi.
