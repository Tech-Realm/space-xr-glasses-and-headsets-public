# Evidence: xr-target-readiness

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check xr-target-readiness`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: good-site-ready
    description: "template site passes every readiness rule"
    run: "python3 code/xr_ready.py code/site"
    expect_exit: 0
    expect_regex: "XR READY"
    timeout: 120
  - name: bad-site-caught
    description: "a page that auto-starts a session over http fails"
    run: "python3 code/xr_ready.py outcome/fixtures/bad-site"
    expect_exit: 1
    expect_regex: "XR NOT READY \\([4-9]\\)"
    timeout: 120
rubric:
  - "Page enters VR on Quest Browser and Vision Pro Safari after a deploy."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:31:30 | local-lint | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:04:20 | local-lint | default | darwin-a8f040c2 | PASS | 0.4 |
| 2026-12-04T18:04:20 | local-lint | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:04:20 | local-lint | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T18:15:27 | local-lint | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:15:28 | local-lint | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:15:28 | local-lint | default | darwin-a8f040c2 | PASS | 0.47 |

## Inputs (fixtures)

- `outcome/fixtures/bad-site`

