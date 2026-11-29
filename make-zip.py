# Build exercises.zip (exercises/ + starter-kit/) before every project render.
# Runs locally and on Netlify via `pre-render` in _quarto.yml. Standard library only.
#
# Only rewrites exercises.zip when its contents change. `quarto preview` watches
# the project folder, so rewriting an identical zip on every render would trigger
# another render, in an endless reload loop.
import fnmatch
import io
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCES = ["exercises", "starter-kit"]
SKIP_DIRS = {"_site", ".quarto", "_freeze"}
SKIP_FILES = ["*.html", ".DS_Store"]
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # same bytes for the same contents

buf = io.BytesIO()
count = 0
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
    for src in SOURCES:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, src)):
            dirnames[:] = sorted(d for d in dirnames
                                 if d not in SKIP_DIRS and not d.endswith("_files"))
            for name in sorted(filenames):
                if any(fnmatch.fnmatch(name, pat) for pat in SKIP_FILES):
                    continue
                path = os.path.join(dirpath, name)
                info = zipfile.ZipInfo(os.path.relpath(path, ROOT), FIXED_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(path, "rb") as f:
                    zf.writestr(info, f.read())
                count += 1

new = buf.getvalue()
out = os.path.join(ROOT, "exercises.zip")
try:
    with open(out, "rb") as f:
        old = f.read()
except FileNotFoundError:
    old = None

if new == old:
    print(f"exercises.zip: {count} files (unchanged)")
else:
    with open(out, "wb") as f:
        f.write(new)
    print(f"exercises.zip: {count} files (updated)")
