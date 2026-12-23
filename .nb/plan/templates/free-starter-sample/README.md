# Free Starter Sample Plan

A minimal, domain-agnostic layerable plan template (<= 150 lines in `concise.md`, 2-plan integration chain) ready for **Free Community Tier** and **IntelliJ / VS Code** workspace bundling.

## Quickstart
```bash
cp -r .nb/plan/templates/free-starter-sample .nb/plan/l1/my-feature
python3 .nb/plan/scripts/build_plan_dag.py
python3 .nb/plan/scripts/validate_dag.py
.nb/bin/percipience plan evaluate --target domain_sample_feature --tier free --enforce
```
