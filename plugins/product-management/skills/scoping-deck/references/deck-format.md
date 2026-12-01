# Neutral slide generator

Requires Python 3.10+ and `python-pptx`. Install once, ideally in a virtual
environment:

```sh
python -m pip install -r scripts/requirements.txt
```

Run from the user's project, pointing at this skill's script:

```sh
python "<path-to-this-skill>/scripts/build_deck.py" deck.json output.pptx
```

The JSON must be an object with a non-empty `slides` array. Every slide has a
`type` and a `title`. Supported types:

```json
{
  "slides": [
    {"type": "cover", "title": "Product brief", "subtitle": "A neutral example"},
    {"type": "section", "title": "Discovery"},
    {"type": "bullets", "title": "Findings", "items": ["First point", "Second point"]},
    {"type": "two-column", "title": "Scope", "left": ["In scope"], "right": ["Out of scope"]}
  ]
}
```

Titles are limited to 100 characters; subtitles to 150. Each list must contain
one to five non-empty strings of at most 120 characters. Split dense material
into multiple slides. The generator rejects invalid input and will not
overwrite an existing output file. Keep input and output in the user's
project; never write generated files inside the skill folder. Shapes and
colors are intentionally neutral; no logos, fonts or images are bundled.
