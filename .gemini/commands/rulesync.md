---
description: Regenerate every AI-tool rule projection from the canonical .rulesync tree
---
Please perform the following actions:
1. Run the mandatory projection:
   ```bash
   ./.nb/bin/percipience rulesync generate --targets "*" --features "*"
   ```
2. Run the drift gate:
   ```bash
   ./.nb/bin/percipience rulesync check --targets "*" --features "*"
   ```
3. If the gate reports `RULESYNC_PROJECTION_DRIFT`, inspect the listed paths and
   fix the canonical source under `.rulesync/` before regenerating. Never edit a
   generated tool file directly.
4. Report the target count, feature count, and whether the projection is clean.
