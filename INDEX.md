<!-- lp:generated:start -->
# XR glasses and headsets (public packs): pack index

Space `xr-glasses-and-headsets-public` · category xr-games · visibility public-approved · owner waleed

## xr-games

### spatial-video-sbs 1.0.0

Make stereo 3D video for headsets and XR glasses: combine left/right camera clips into full or half side-by-side MP4, and know the MV-HEVC route for Vision Pro spatial video

Goal: A stereo video file that plays as 3D in headset players and XREAL 3D mode: frame-synced left/right, correct SBS layout and resolution.

- path: `spatial-video-sbs/`
- keys: none
- tools: ffmpeg, ffprobe, bash
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via ffmpeg-local · reliability 4/4

### webxr-hand-tracking 1.0.0

Show the user's tracked hands (25 joints each) in a WebXR scene and detect a pinch, with a simulated hand outside a headset for testing

Goal: Hand joints drawn every frame from `XRHand`, a pinch gesture (thumb tip to index tip under 2 cm) firing events, and the same code testable headless with recorded joint data.

- path: `webxr-hand-tracking/`
- keys: none
- tools: python3, playwright-python, chromium
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via static-local · reliability 7/7

### webxr-session-starter 1.0.0

Start an immersive WebXR VR or AR session from a button with feature detection, and fall back to an inline 3D view when XR is unavailable

Goal: One page that works everywhere: on a headset it offers Enter VR / Enter AR (only for supported modes), elsewhere it renders the same scene inline with no errors.

- path: `webxr-session-starter/`
- keys: none
- tools: python3, playwright-python, chromium
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via static-local · reliability 7/7

### xr-target-readiness 1.0.0

Check a web app is ready for Quest Browser and Vision Pro Safari (HTTPS, user-gesture session start, reference-space fallback, permissions policy, viewport) before testing on a headset

Goal: Catch the common reasons a WebXR page fails on a headset with a static lint, so headset testing time is spent on the experience, not setup.

- path: `xr-target-readiness/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via local-lint · reliability 7/7
<!-- lp:generated:end -->
