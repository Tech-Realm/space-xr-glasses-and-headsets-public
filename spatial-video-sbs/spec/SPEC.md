# spatial-video-sbs

## Goal
A stereo video file that plays as 3D in headset players and XREAL 3D mode: frame-synced left/right, correct SBS layout and resolution.

## Steps
1. Sync the two clips (same start frame; use a clap or flash). Trim with `-ss` per input if needed.
2. Full SBS (each eye full width): `bash code/make_sbs.sh left.mp4 right.mp4 out.mp4 full`.
3. Half SBS (each eye squeezed, same width as one eye; what many glasses' 3D modes expect): `... half`.
4. XREAL Air on a Mac/phone: 3D SBS mode on the glasses turns 3840x1080 or half-SBS 1920x1080 into 3D; play full screen.
5. Vision Pro spatial video is MV-HEVC: use Apple's AVFoundation MV-HEVC encoding (macOS 14+/Xcode) or a converter that writes MV-HEVC; keep the SBS master.
6. Check: `bash code/make_sbs.sh` on synthetic inputs, then ffprobe the size.

## Edge cases
- Different frame rates/resolutions: the script scales and sets fps to the left clip's values.
- Large disparity hurts: keep cameras ~6.5 cm apart for people-scale scenes.

## Don'ts
- Don't swap eyes (left must be on the left).
- Don't upload stereo clips of people without consent.
