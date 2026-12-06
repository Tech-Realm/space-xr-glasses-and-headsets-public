# Evidence: webxr-session-starter

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check webxr-session-starter`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: inline-fallback
    description: "no headset: detection finishes, inline view renders, no console errors"
    run: python3 _shared/tools/webgl_check.py code --js "window.__xr.detected === true" --js "window.__xr.mode === 'inline'"  --shot out/inline-fallback.png
    expect_exit: 0
    expect_regex: "RESULT OK"
    timeout: 240
    network: true
rubric:
  - "On Quest Browser: Enter VR and Enter AR appear; both sessions start and end cleanly."
  - "On Vision Pro Safari: Enter VR works."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:31:29 | static-local | default | darwin-a8f040c2 | PASS | 3.85 |
| 2026-12-04T18:04:22 | static-local | default | darwin-a8f040c2 | PASS | 3.47 |
| 2026-12-04T18:04:26 | static-local | default | darwin-a8f040c2 | PASS | 3.9 |
| 2026-12-04T18:04:30 | static-local | default | darwin-a8f040c2 | PASS | 3.56 |
| 2026-12-04T18:15:29 | static-local | default | darwin-a8f040c2 | PASS | 5.53 |
| 2026-12-04T18:15:32 | static-local | default | darwin-a8f040c2 | PASS | 3.3 |
| 2026-12-04T18:15:35 | static-local | default | darwin-a8f040c2 | PASS | 3.39 |

