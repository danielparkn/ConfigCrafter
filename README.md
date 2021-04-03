# ConfigCrafter

ConfigCrafter is my solo project for sketching curated configuration templates when I do exploratory builds. Because I work on this in pockets of free time, the tool keeps a library of practical skeletons and spits out configuration fragments that match a chosen stack, deployment style, and risk level.

## What it is
- A CLI that can draft sample config fragments for web, trading, AI, and tooling apps.
- A small library of templates plus a randomization layer to pick infrastructure, runtime, and tooling details that feel coherent.
- A way to capture my own notes about what needs to change before actually wiring something live.

## Project structure
- `src/config_crafter/` holds the library code for the generator, serializer, and CLI glue.
- `tests/` keeps sanity checks so the builder stays sane as I tweak templates.
- `docs/` hosts usage notes so I avoid blackboxing the experience later.

## Next steps
1. Fill in the stack templates and selection logic.
2. Build the CLI parser and output formatting.
3. Keep iterating with small commits that track my thinking.
