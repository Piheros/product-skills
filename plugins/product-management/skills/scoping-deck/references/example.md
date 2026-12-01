# Scoping deck example

See `example-deck.json` in this folder: a six-slide scoping deck for the
fictional "Fieldnote" offline reports project. Generate it with:

```sh
python scripts/build_deck.py references/example-deck.json /tmp/example.pptx
```

Story: objective, current workflow and pains, MVP scope (in / out), KPIs,
decisions needed. Each title states one message; every figure in it is
labeled fictional.
