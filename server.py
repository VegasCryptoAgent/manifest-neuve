#!/usr/bin/env python3
"""Static server for Manifest Neuve immersive experience."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import mimetypes
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent

mimetypes.add_type("application/wasm", ".wasm")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("font/woff", ".woff")
mimetypes.add_type("image/ktx2", ".ktx2")
mimetypes.add_type("image/avif", ".avif")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("video/mp4", ".mp4")
mimetypes.add_type("video/webm", ".webm")
mimetypes.add_type("audio/mp4", ".m4a")
mimetypes.add_type("application/manifest+json", ".webmanifest")

FALLBACK_EXTS = {
    ".avif": [".webp", ".png", ".jpg", ".jpeg"],
    ".webp": [".png", ".jpg", ".jpeg", ".avif"],
    ".png": [".webp", ".jpg", ".jpeg", ".avif"],
    ".jpg": [".jpeg", ".png", ".webp"],
    ".jpeg": [".jpg", ".png", ".webp"],
}


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript",
        ".mjs": "application/javascript",
        ".wasm": "application/wasm",
        ".woff2": "font/woff2",
        ".woff": "font/woff",
        ".ktx2": "image/ktx2",
        ".avif": "image/avif",
        ".webp": "image/webp",
        ".mp4": "video/mp4",
        ".webm": "video/webm",
        ".m4a": "audio/mp4",
        ".json": "application/json",
        ".webmanifest": "application/manifest+json",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def translate_path(self, path):
        # default translate
        return super().translate_path(path)

    def do_GET(self):
        raw = self.path.split("?", 1)[0]
        path = unquote(raw)
        rel = path.lstrip("/")

        def try_file(rel_path: str):
            fp = (ROOT / rel_path).resolve()
            try:
                fp.relative_to(ROOT)
            except ValueError:
                return None
            if fp.is_file() and fp.stat().st_size > 0:
                # reject HTML mistake files for binary assets
                if rel_path.startswith("b/") or rel_path.endswith((".wasm", ".ktx2", ".mp4")):
                    head = fp.read_bytes()[:15]
                    if head.startswith(b"<!DOCTYPE") or head.startswith(b"<!doctype") or head.startswith(b"<html"):
                        return None
                return fp
            return None

        # exact
        fp = try_file(rel)
        if fp is None and "/" in rel:
            # format fallback for b/* 
            stem, dot, ext = rel.rpartition(".")
            if dot and f".{ext}" in FALLBACK_EXTS:
                for alt in FALLBACK_EXTS[f".{ext}"]:
                    cand = stem + alt
                    fp = try_file(cand)
                    if fp:
                        # serve with original requested content-type if possible
                        self.path = "/" + cand
                        return super().do_GET()
            # extensionless: try formats
            if "." not in Path(rel).name:
                for alt in [".png", ".webp", ".avif", ".jpg", ".jpeg", ".ktx2", ".mp4", ".webm", ".m4a", ".json"]:
                    fp = try_file(rel + alt)
                    if fp:
                        self.path = "/" + rel + alt
                        return super().do_GET()

        if fp is not None:
            return super().do_GET()

        file_path = (ROOT / rel).resolve()
        try:
            file_path.relative_to(ROOT)
        except ValueError:
            self.send_error(403)
            return

        if file_path.is_dir():
            index = file_path / "index.html"
            if index.is_file():
                self.path = "/" + str(index.relative_to(ROOT)).replace("\\", "/")
                return super().do_GET()

        if not rel or rel.endswith("/") or rel in {
            "en", "ar", "de", "es", "fr", "hk", "it", "ja", "ko", "pt", "th", "tr", "zh"
        }:
            for candidate in [ROOT / rel / "index.html", ROOT / "en" / "index.html", ROOT / "index.html"]:
                if candidate.is_file():
                    self.path = "/" + str(candidate.relative_to(ROOT)).replace("\\", "/")
                    return super().do_GET()

        self.send_error(404, f"Not found: {path}")

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5200
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Manifest Neuve → http://127.0.0.1:{port}/")
    print(f"Also try       → http://127.0.0.1:{port}/en/")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
