"""Fetch pinned browser bundles, verify npm archive integrity, and preserve licenses.

Only exact archive members are read; no tar archive is extracted to disk.
Normal app startup uses committed bundles and does not require Node or a CDN.
"""
import base64
import hashlib
import io
import json
import tarfile
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = [
    ("marked", "15.0.12", {"lib/marked.umd.js":"marked.min.js"}),
    ("dompurify", "3.4.16", {"dist/purify.min.js":"purify.min.js"}),
    ("dagre", "0.8.5", {"dist/dagre.min.js":"dagre.min.js"}),
    ("@antv/x6", "1.35.0", {"dist/x6.js":"x6.js", "dist/x6.css":"x6.css"}),
]


def fetch(url):
    with urllib.request.urlopen(url, timeout=45) as response:
        return response.read()


def main():
    vendor = ROOT / "public" / "vendor"
    vendor.mkdir(exist_ok=True)
    manifest = []
    for package, version, members in PACKAGES:
        metadata = json.loads(fetch("https://registry.npmjs.org/" + urllib.parse.quote(package, safe="") + "/" + version))
        dist = metadata["dist"]
        raw = fetch(dist["tarball"])
        algorithm, expected = dist["integrity"].split("-", 1)
        actual = base64.b64encode(hashlib.new(algorithm, raw).digest()).decode()
        if actual != expected:
            raise ValueError("npm archive integrity mismatch: " + package)
        info = {"package":package,"version":version,"tarball":dist["tarball"],"integrity":dist["integrity"],"files":{}}
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as archive:
            for source, filename in members.items():
                content = archive.extractfile("package/" + source).read()
                (vendor / filename).write_bytes(content)
                info["files"][filename] = hashlib.sha256(content).hexdigest()
            license_member = next((name for name in archive.getnames() if name.lower() in (
                "package/license", "package/license.md", "package/license.txt")), None)
            if not license_member:
                raise ValueError("Missing license: " + package)
            license_name = package.replace("@", "").replace("/", "-") + ".LICENSE.txt"
            (vendor / license_name).write_bytes(archive.extractfile(license_member).read())
        manifest.append(info)
        print(package + " " + version, flush=True)
    (vendor / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
