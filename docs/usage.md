# Usage notes for ConfigCrafter

ConfigCrafter is a pure-logic helper that never actually deploys anything, so you run it from a Python shell or with `python -m` while you daydream about stack wiring.

## Basic command

```bash
python -m config_crafter.cli --theme ai --risk high --notes "prototype for a weekend research lab" --count 2
```

Each iteration prints something like:

```
Theme: ai (risk high)
Stack:
  Runtime: python
  Storage: mlflow
  Deployment: Kubernetes
  Observability: Grafana
Notes: prototype for a weekend research lab
----------------------------------------
```

## Arguments at a glance

- `--theme`: pick from `web2`, `web3`, `ai`, `trading`, `tooling` so the templates feel targeted.
- `--risk`: `low`, `medium`, or `high` to remind yourself how much guardrail you want.
- `--notes`: stash a line about why you are drafting this configuration.
- `--count`: how many variants to produce in one go.
- `--seed`: get reproducible drafts when you revisit the idea later.
