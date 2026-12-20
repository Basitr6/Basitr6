from pathlib import Path
from xml.etree import ElementTree
import re

readme = Path("README.md").read_text()
assets = set(re.findall(r'assets/[A-Za-z0-9_-]+\.svg', readme))
assert assets, "Missing profile graphics"
for asset in assets:
    root = ElementTree.parse(asset).getroot()
    assert root.tag.endswith("}svg") and root.get("viewBox"), asset
print(f"Verified {len(assets)} linked SVG files.")
