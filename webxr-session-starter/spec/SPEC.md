# webxr-session-starter

## Goal
One page that works everywhere: on a headset it offers Enter VR / Enter AR (only for supported modes), elsewhere it renders the same scene inline with no errors.

## Steps
1. Copy `code/` and serve over HTTPS (WebXR needs a secure context; localhost is allowed for development).
2. The page asks `navigator.xr.isSessionSupported()` for `immersive-vr` and `immersive-ar` and only shows buttons for supported modes.
3. Sessions start from a click (user activation) with `local-floor` reference space and `hand-tracking` as an optional feature.
4. On session end the inline loop resumes.
5. Check: `python3 _shared/tools/webgl_check.py code --js "window.__xr.mode === 'inline'"`.
6. On a headset: open the page in Quest Browser / Vision Pro Safari and enter VR (rubric).

## Edge cases
- Vision Pro Safari: immersive-vr only (no immersive-ar for web pages at the time of writing).
- Quest Browser supports immersive-ar (passthrough).
- Reference space `local-floor` can be missing: the template falls back to `local`.

## Don'ts
- Don't request a session on page load (it is rejected without a user gesture).
- Don't make features required unless the experience cannot work without them.
