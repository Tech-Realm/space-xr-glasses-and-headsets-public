# Evidence: spatial-video-sbs

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check spatial-video-sbs`.

## Checks

```yaml
# Run with the pack folder as the working directory.
checks:
  - name: full-sbs
    description: "two synthetic 960x540 eyes become a 1920x540 full-SBS file"
    run: "mkdir -p out && ffmpeg -hide_banner -loglevel error -y -f lavfi -i testsrc2=size=960x540:rate=30 -t 1 out/l.mp4 && ffmpeg -hide_banner -loglevel error -y -f lavfi -i smptebars=size=960x540:rate=30 -t 1 out/r.mp4 && bash code/make_sbs.sh out/l.mp4 out/r.mp4 out/sbs.mp4 full"
    expect_exit: 0
    expect_regex: "SBS full 1920,540"
    timeout: 120
  - name: half-sbs
    description: "half-SBS keeps one-eye width"
    run: "mkdir -p out && ffmpeg -hide_banner -loglevel error -y -f lavfi -i testsrc2=size=960x540:rate=30 -t 1 out/l.mp4 && ffmpeg -hide_banner -loglevel error -y -f lavfi -i smptebars=size=960x540:rate=30 -t 1 out/r.mp4 && bash code/make_sbs.sh out/l.mp4 out/r.mp4 out/half.mp4 half"
    expect_exit: 0
    expect_regex: "SBS half 960,540"
    timeout: 120
rubric:
  - "Plays as 3D on the glasses (3D mode) or a headset player with comfortable depth."
```

## Version 1.0.0: 4 of 4 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:31:21 | ffmpeg-local | default | darwin-a8f040c2 | PASS | 1.82 |
| 2026-12-04T18:15:19 | ffmpeg-local | default | darwin-a8f040c2 | PASS | 4.38 |
| 2026-12-04T18:15:23 | ffmpeg-local | default | darwin-a8f040c2 | PASS | 3.81 |
| 2026-12-04T18:15:27 | ffmpeg-local | default | darwin-a8f040c2 | PASS | 4.04 |

