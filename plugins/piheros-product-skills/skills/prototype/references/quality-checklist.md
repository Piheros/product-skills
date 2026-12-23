# Prototype quality checklist

## Build

### Fidelity
- [ ] Every frame in scope is mapped to a route or state, or listed as skipped.
- [ ] Colors, type and spacing come from Figma variables or styles, not guesses.
- [ ] Rendered screens were compared with source frames (screenshots), and
      differences are reported.

### Behavior
- [ ] Navigation follows Figma prototype links.
- [ ] Empty, loading and error states exist where designed.
- [ ] No business behavior is invented; mocks are labeled as mocks.
- [ ] Guided journeys work end to end.

### Quality
- [ ] Build passes without errors.
- [ ] Keyboard navigation, focus, labels and contrast are checked.
- [ ] Works on the target viewport(s) (mobile / desktop).
- [ ] No secrets, tokens or real personal data in code or commits.

### Delivery
- [ ] Mapping and test report are written.
- [ ] Deployment only after explicit approval; client-side passwords are not
      presented as security.

## Align with a design system

- [ ] Target guidance is supplied and authorized; nothing proprietary copied.
- [ ] Mapping approved before changes.
- [ ] Content, information architecture and behavior preserved unless approved.
- [ ] Tokens used instead of hard-coded values.
- [ ] Build, interactions, accessibility and responsive layouts tested.
- [ ] Deviations and missing assets reported; no compliance claim without evidence.
