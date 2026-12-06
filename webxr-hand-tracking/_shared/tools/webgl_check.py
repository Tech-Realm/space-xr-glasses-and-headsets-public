#!/usr/bin/env python3
"""Headless WebGL outcome checker for XR & games packs (stdlib + Python Playwright, Chromium only).

usage: webgl_check.py <dir-or-url> [--page index.html] [--size 800x600] [--wait JS] [--timeout-ms 30000]
                      [--js EXPR ...] [--steps steps.json] [--fps-min N] [--shot out.png] [--allow-console REGEX]

Proves (prints PASS/FAIL per assertion, last line RESULT OK|RESULT FAIL, exit 0 only when all pass):
  - the page loads over a local static server (dir) with HTTP 200
  - the --wait expression becomes truthy (default: window.__ready === true)
  - no console errors / uncaught page errors (except --allow-console)
  - every --js expression is truthy
  - --steps: JSON list of {"press": key, "hold_ms": n} | {"click": selector} | {"reload": true} | {"wait": ms}
             | {"js": expr} (must be truthy) | {"scroll": px} | {"eval": code} (run, result ignored)
  - frames per second, sampled by counting requestAnimationFrame callbacks over 2 s (no page cooperation needed)
  - a screenshot is written and is not blank (luminance std-dev > 2, needs Pillow)
WebGL runs on SwiftShader (software). It is slow (a few fps for heavy scenes): FPS here is a smoke signal, real
budgets are measured on a device. Never use WebKit for this on macOS: it can open a visible window.
"""
import argparse, functools, http.server, json, os, re, socketserver, sys, threading, time

ARGS = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
RAF_COUNTER = """
(() => { window.__rafCount = 0; const raf = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = (cb) => raf((t) => { window.__rafCount++; cb(t); }); })();
"""


def serve(directory):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map,
                              **{".mjs": "text/javascript", ".js": "text/javascript", ".glb": "model/gltf-binary", ".wasm": "application/wasm"})

        def log_message(self, *a, **k):
            pass
    httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=directory))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, "http://127.0.0.1:%d/" % httpd.server_address[1]


def not_blank(path):
    try:
        from PIL import Image, ImageStat
    except ImportError:
        return None
    im = Image.open(path).convert("L")
    return ImageStat.Stat(im).stddev[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--page", default="index.html")
    ap.add_argument("--size", default="800x600")
    ap.add_argument("--wait", default="window.__ready === true")
    ap.add_argument("--timeout-ms", type=int, default=30000)
    ap.add_argument("--js", action="append", default=[])
    ap.add_argument("--steps")
    ap.add_argument("--fps-min", type=float, default=0)
    ap.add_argument("--shot")
    ap.add_argument("--allow-console")
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("FAIL playwright missing: pip install playwright && python3 -m playwright install chromium")
        print("RESULT FAIL")
        return 2
    if re.match(r"^https?://", a.target):
        url = a.target
    else:
        _, base = serve(os.path.abspath(a.target))
        url = base + a.page
    w, h = (int(x) for x in a.size.split("x"))
    allow = re.compile(a.allow_console) if a.allow_console else None
    errors, fails = [], 0

    def ok(cond, msg):
        nonlocal fails
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            fails += 1

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=ARGS)
        page = b.new_page(viewport={"width": w, "height": h})
        page.add_init_script(RAF_COUNTER)
        page.on("console", lambda m: m.type == "error" and not (allow and allow.search(m.text)) and errors.append(m.text))
        page.on("pageerror", lambda e: errors.append("pageerror: %s" % e))
        r = page.goto(url, wait_until="load", timeout=a.timeout_ms)
        ok(r is not None and r.status == 200, "page loads 200 (%s)" % (r.status if r else "no response"))
        try:
            page.wait_for_function(a.wait, timeout=a.timeout_ms)
            ok(True, "ready: %s" % a.wait)
        except Exception:
            ok(False, "ready: %s (timed out)" % a.wait)
        if a.steps:
            for st in json.load(open(a.steps)):
                if "press" in st:
                    page.keyboard.down(st["press"]); page.wait_for_timeout(st.get("hold_ms", 80)); page.keyboard.up(st["press"])
                elif "click" in st:
                    page.click(st["click"])
                elif "reload" in st:
                    page.reload(wait_until="load")
                    try:
                        page.wait_for_function(a.wait, timeout=a.timeout_ms)
                    except Exception:
                        ok(False, "ready after reload")
                elif "wait" in st:
                    page.wait_for_timeout(st["wait"])
                elif "scroll" in st:
                    page.mouse.wheel(0, st["scroll"]); page.wait_for_timeout(400)
                elif "eval" in st:
                    page.evaluate(st["eval"])
                elif "js" in st:
                    v = page.evaluate("() => { try { return !!(%s) } catch (e) { return false } }" % st["js"])
                    ok(v, "step js: %s" % st["js"])
        for expr in a.js:
            v = page.evaluate("() => { try { return !!(%s) } catch (e) { return false } }" % expr)
            ok(v, "js: %s" % expr)
        c0 = page.evaluate("window.__rafCount"); t0 = time.time()
        page.wait_for_timeout(2000)
        fps = (page.evaluate("window.__rafCount") - c0) / (time.time() - t0)
        print("INFO fps %.1f (SwiftShader, %s)" % (fps, a.size))
        if a.fps_min:
            ok(fps >= a.fps_min, "fps >= %s" % a.fps_min)
        shot = a.shot or os.path.join("out", "shot.png")
        os.makedirs(os.path.dirname(os.path.abspath(shot)), exist_ok=True)
        page.screenshot(path=shot)
        sd = not_blank(shot)
        if sd is None:
            print("INFO Pillow missing, blank check skipped")
        else:
            ok(sd > 2, "screenshot not blank (stddev %.1f) %s" % (sd, shot))
        ok(not errors, "no console errors" + ("" if not errors else ": " + " | ".join(errors[:3])[:400]))
        b.close()
    print("RESULT OK" if not fails else "RESULT FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
