# Evidence: webxr-hand-tracking

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check webxr-hand-tracking`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: simulated-hand-renders
    description: "25 joints drawn from the recorded hand, pinch state computed, no console errors"
    run: python3 _shared/tools/webgl_check.py code --js "window.__hand.joints === 25" --js "typeof window.__hand.pinching === 'boolean'" --shot out/simulated-hand-renders.png
    expect_exit: 0
    expect_regex: "RESULT OK"
    timeout: 240
    network: true
rubric:
  - "On Quest: both hands visible and pinch fires reliably; no jitter at rest."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:31:25 | static-local | default | darwin-a8f040c2 | PASS | 4.28 |
| 2026-12-04T18:04:22 | static-local | default | darwin-a8f040c2 | PASS | 3.51 |
| 2026-12-04T18:04:26 | static-local | default | darwin-a8f040c2 | PASS | 3.98 |
| 2026-12-04T18:04:30 | static-local | default | darwin-a8f040c2 | PASS | 3.53 |
| 2026-12-04T18:15:23 | static-local | default | darwin-a8f040c2 | PASS | 6.47 |
| 2026-12-04T18:15:29 | static-local | default | darwin-a8f040c2 | PASS | 6.58 |
| 2026-12-04T18:15:34 | static-local | default | darwin-a8f040c2 | PASS | 4.34 |

