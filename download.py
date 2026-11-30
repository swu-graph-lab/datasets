#!/usr/bin/env python3
"""Download a versioned SWU Graph Lab data archive and verify its SHA-256."""
from pathlib import Path
import argparse
import hashlib
import json
import urllib.request
import urllib.error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dataset', nargs='?', help='Dataset ID, e.g. lnahc-cora-cc')
    parser.add_argument('--list', action='store_true', help='List versions and availability')
    parser.add_argument('--all', action='store_true', help='Download every mirrored ZIP archive')
    parser.add_argument('--output', type=Path, default=Path('downloads'))
    args = parser.parse_args()
    catalog = json.loads((Path(__file__).resolve().parent / 'catalog.json').read_text(encoding='utf-8'))
    items = catalog['datasets']
    if args.list or (not args.dataset and not args.all):
        for item in items:
            print(f"{item['id']:26} {item['method']:10} {item['availability']}")
        return
    if args.dataset and args.all:
        parser.error('Choose a dataset ID or --all, not both.')
    selected = [i for i in items if i.get('archive')] if args.all else [i for i in items if i['id'] == args.dataset]
    if not selected:
        parser.error('Unknown dataset. Run --list for IDs.')
    args.output.mkdir(parents=True, exist_ok=True)
    for item in selected:
        if 'archive' not in item:
            print(f"{item['id']}: use its upstream source or loader: {item.get('loader_url', item['source_url'])}")
            continue
        filename = item['archive']
        if Path(filename).name != filename:
            raise ValueError('Invalid archive filename in manifest')
        target = args.output / filename
        if target.exists():
            if hashlib.sha256(target.read_bytes()).hexdigest() == item['sha256']:
                print(f'Verified (already downloaded): {target}')
                continue
            raise RuntimeError(f'Existing file has a different checksum: {target}')
        temporary = target.with_suffix(target.suffix + '.part')
        for attempt in range(3):
            digest = hashlib.sha256()
            try:
                request = urllib.request.Request(item['download_url'], headers={'User-Agent': 'SWU-Graph-Lab-Datasets'})
                with urllib.request.urlopen(request, timeout=60) as response, temporary.open('wb') as out:
                    while chunk := response.read(1024 * 1024):
                        digest.update(chunk)
                        out.write(chunk)
                if digest.hexdigest() != item['sha256']:
                    raise RuntimeError(f'Checksum mismatch: {filename}')
                temporary.replace(target)
                break
            except (urllib.error.URLError, OSError) as error:
                if isinstance(error, urllib.error.HTTPError) and error.code not in [408, 429, 500, 502, 503, 504]:
                    raise
                if attempt == 2:
                    raise
                print(f'Connection interrupted; retrying {filename} ({attempt + 2}/3).', flush=True)
            finally:
                if temporary.exists():
                    temporary.unlink()
        print(f'Downloaded and verified: {target}', flush=True)


if __name__ == '__main__':
    main()
