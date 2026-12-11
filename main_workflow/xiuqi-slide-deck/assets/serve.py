#!/usr/bin/env python3
"""Serve this folder and let its index.html editor save in place.

This file lives in the results folder beside index.html. Run it from anywhere:

    python serve.py [--port 7676] [--bind 127.0.0.1]

Then open http://localhost:7676/index.html. The editor autosaves with
PUT /index.html. Only existing top-level *.html files and slide.md in the served
folder can be written, so a page cannot write elsewhere. Standard library only.
"""
import argparse
import os
import sys
import tempfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MAX_BYTES = 64 * 1024 * 1024  # decks embed images as data URIs


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def _target(self):
        name = self.path.split('?', 1)[0].lstrip('/')
        root = Path(self.directory).resolve()
        target = (root / name).resolve()
        if '/' in name or target.parent != root or not (target.suffix == '.html' or name == 'slide.md') or not target.is_file():
            return None
        return target

    def do_PUT(self):
        target = self._target()
        length = int(self.headers.get('Content-Length') or 0)
        if target is None or not 0 < length <= MAX_BYTES:
            self.send_error(403 if target is None else 413, 'Only an existing top-level .html file or slide.md can be saved')
            return
        data = self.rfile.read(length)
        fd, tmp = tempfile.mkstemp(dir=target.parent, prefix='.save-', suffix='.tmp')
        try:
            with os.fdopen(fd, 'wb') as f:
                f.write(data)
            os.replace(tmp, target)
        except OSError as err:
            Path(tmp).unlink(missing_ok=True)
            self.send_error(500, str(err))
            return
        self.send_response(204)
        self.end_headers()

    def log_message(self, fmt, *args):
        if self.command != 'PUT':
            super().log_message(fmt, *args)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--port', type=int, default=7676, help="port to serve on (default: %(default)s)")
    parser.add_argument('--bind', default='127.0.0.1')
    args = parser.parse_args()
    folder = str(Path(__file__).resolve().parent)
    if not Path(folder, 'index.html').is_file():
        sys.exit(f'No index.html beside serve.py in {folder}.')
    handler = lambda *a, **k: Handler(*a, directory=folder, **k)
    with ThreadingHTTPServer((args.bind, args.port), handler) as server:
        print(f'Serving {folder}\nEditor: http://localhost:{args.port}/index.html  (Ctrl+C to stop)')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
