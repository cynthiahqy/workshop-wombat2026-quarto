# Build exercises.zip (exercises/ + starter-kit/) before every project render.
# Runs locally and on Netlify via `pre-render` in _quarto.yml. Standard library only.
import fnmatch
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCES = ["exercises", "starter-kit"]
SKIP_DIRS = {"_site", ".quarto", "_freeze"}
SKIP_FILES = ["*.html", ".DS_Store"]

out = os.path.join(ROOT, "exercises.zip")
count = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
    for src in SOURCES:
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, src)):
            dirnames[:] = sorted(d for d in dirnames
                                 if d not in SKIP_DIRS and not d.endswith("_files"))
            for name in sorted(filenames):
                if any(fnmatch.fnmatch(name, pat) for pat in SKIP_FILES):
                    continue
                path = os.path.join(dirpath, name)
                zf.write(path, os.path.relpath(path, ROOT))
                count += 1
print(f"exercises.zip: {count} files")
