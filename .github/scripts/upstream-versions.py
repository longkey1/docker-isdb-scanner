import json
import re
import sys
from pathlib import Path


BASELINE = ((1, 3, 3), (1, 3, 2))


def version_string(version):
    return ".".join(map(str, version))


def read_releases(path, component, baseline):
    pattern = r"v([0-9]+\.[0-9]+\.[0-9]+)" if component == 0 else r"([0-9]+\.[0-9]+\.[0-9]+)"
    for page in json.loads(Path(path).read_text()):
        for release in page:
            match = re.fullmatch(pattern, release["tag_name"])
            if not match or release["draft"] or release["prerelease"]:
                continue

            number = match[1]
            version = tuple(map(int, number.split(".")))
            if version <= baseline:
                continue

            required = (
                {"isdb-scanner", "isdb-scanner-arm"} if component == 0 else
                {f"recisdb_{number}-1_{arch}.deb" for arch in ("amd64", "arm64")}
            )
            assets = {asset["name"] for asset in release["assets"]}
            if not required <= assets:
                print(f"Skipping {release['html_url']}, missing {', '.join(sorted(required - assets))}", file=sys.stderr)
                continue
            yield release["published_at"], component, version


def main(scanner_releases, recisdb_releases):
    events = sorted(
        event
        for component, path in enumerate((scanner_releases, recisdb_releases))
        for event in read_releases(path, component, BASELINE[component])
    )
    current = list(BASELINE)
    combinations = dict.fromkeys([tuple(current)])
    for _, component, version in events:
        pair = current.copy()
        pair[component] = version
        combinations.setdefault(tuple(pair))
        current[component] = max(current[component], version)

    rolling = tuple(current)
    for pair in combinations:
        if pair != rolling:
            print(*map(version_string, pair))
    print(*map(version_string, rolling))


if __name__ == "__main__":
    main(*sys.argv[1:])
