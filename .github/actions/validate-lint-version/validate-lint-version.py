import re
import tomllib
from pathlib import Path

catalog = "gradle/libs.versions.toml"
versions = tomllib.loads(Path(catalog).read_text(encoding="utf-8"))["versions"]
agp = versions.get("android-agp")
lint = versions.get("android-lint")
match = re.fullmatch(r"([0-9]+)\.([0-9]+\.[0-9]+)", str(agp))
if not match:
    print(f"::error file={catalog}::Expected android-agp to be an X.Y.Z version, found {agp!r}")
    raise SystemExit(1)

major, minor_patch = match.groups()
expected = f"{int(major) + 23}.{minor_patch}"
if lint != expected:
    print(f"::error file={catalog}::android-agp {agp} requires android-lint {expected}, found {lint!r}")
    raise SystemExit(1)

print(f"android-agp {agp} and android-lint {lint} are aligned.")
