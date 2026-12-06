const btn = document.getElementById('vr');
navigator.xr?.isSessionSupported('immersive-vr').then((ok) => { btn.hidden = !ok; });
btn.addEventListener('click', async () => {
  const s = await navigator.xr.requestSession('immersive-vr', { optionalFeatures: ['local-floor', 'hand-tracking'] });
  let space; try { space = await s.requestReferenceSpace('local-floor'); } catch { space = await s.requestReferenceSpace('local'); }
});
