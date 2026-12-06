# xr-target-readiness

## Goal
Catch the common reasons a WebXR page fails on a headset with a static lint, so headset testing time is spent on the experience, not setup.

## Steps
1. Run `python3 code/xr_ready.py <site-dir>` on the built site.
2. Fix every FAIL: secure origin, session from a click handler, `local-floor` fallback to `local`, `xr-spatial-tracking` allowed in the Permissions-Policy (needed when the page is in an iframe), a viewport meta tag.
3. Deploy (Cloudflare Pages is fine) and open on the headset (Quest: Meta Quest Browser; Vision Pro: Safari).
4. For local testing on Quest use `adb reverse tcp:8080 tcp:8080` so http://localhost works (secure context).

## Edge cases
- Embedded in an iframe: the parent must `allow="xr-spatial-tracking"`.
- Vision Pro: WebXR immersive-vr with natural input (gaze + pinch arrives as transient-pointer).

## Don'ts
- Don't test only in the desktop WebXR emulator.
- Don't serve over plain http from a LAN IP (not a secure context).
