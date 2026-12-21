#!/usr/bin/env python3
"""Verify the frozen Unity baseline. No Unity, network or third-party modules."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / 'docs/SOURCE_INVENTORY.tsv'


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def safe_path(root, rel):
    path = root / rel
    parts = Path(rel).parts
    if not parts or parts[0] not in ('Assets', 'Packages', 'ProjectSettings') or '..' in parts:
        raise ValueError('Unsafe inventory path')
    if any((root / Path(*parts[:n])).is_symlink() for n in range(1, len(parts)+1)):
        raise ValueError('Refusing to follow symlinks')
    if not path.resolve().is_relative_to(root):
        raise ValueError('Path leaves source directory')
    return path


def rows():
    with TABLE.open(encoding='utf-8', newline='') as f:
        data = list(csv.DictReader(f, delimiter='\t'))
    guids = [r['guid'] for r in data if r['guid'] != '-']
    if (len(data) != 2756 or len({r['path'] for r in data}) != 2756
            or len(guids) != 1465 or len(set(guids)) != len(guids)
            or any(r['policy'] not in ('git', 'hold', 'local') for r in data)):
        raise ValueError('Unexpected baseline inventory')
    return data


def matches(path, row):
    return (path.is_file() and path.stat().st_size == int(row['bytes'])
            and digest(path) == row['sha256'])


def restore(data, source):
    """Only copy absent, verified, vendor-held Assets. Never copy account settings."""
    source = source.expanduser().resolve(strict=True)
    if source == ROOT or ROOT in source.parents or source in ROOT.parents:
        raise ValueError('Choose a separate project directory')
    todo = []
    for r in data:
        if r['policy'] != 'hold':
            continue
        rel = r['path']
        if not rel.startswith('Assets/') or 'PicoSdkPCConfig' in rel:
            raise ValueError('Unexpected restoration scope')
        dest = safe_path(ROOT, rel)
        if dest.exists():
            if not matches(dest, r):
                raise ValueError('An existing file differs; restore cancelled: ' + rel)
            continue
        src = safe_path(source, rel)
        if not matches(src, r):
            raise ValueError('Missing or mismatched restoration input: ' + rel)
        todo.append((src, dest, r))
    if shutil.disk_usage(ROOT).free < sum(int(r['bytes']) for _, _, r in todo):
        raise ValueError('Not enough disk space for restoration')
    for src, dest, r in todo:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with src.open('rb') as inp, dest.open('xb') as out:
            shutil.copyfileobj(inp, out)
        if not matches(dest, r):
            raise ValueError('File changed during restoration: ' + r['path'])
    print('Restored verified files:', len(todo))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='also require licensed source assets')
    parser.add_argument('--sdk', action='store_true', help='also require local package manifests')
    parser.add_argument('--restore-from', type=Path, help='authorised Unity project root, not Assets itself')
    parser.add_argument('--authorised', action='store_true', help='confirm local use rights and closed Editor')
    args = parser.parse_args()
    data = rows()
    if args.restore_from:
        if not args.authorised:
            parser.error('Close Unity, verify rights and explicitly pass --authorised')
        restore(data, args.restore_from)
        args.full = True
    checked = 0
    missing = 0
    errors = []
    for r in data:
        if r['policy'] == 'local' or (r['policy'] == 'hold' and not args.full):
            continue
        p = safe_path(ROOT, r['path'])
        if not p.is_file():
            missing += 1
            errors.append('Missing: ' + r['path'])
        elif not matches(p, r):
            errors.append('Different bytes or LFS pointer: ' + r['path'])
        elif r['guid'] != '-' and not re.search(r'^guid: '+r['guid']+r'\s*$', p.read_text(), re.M):
            errors.append('GUID mismatch: ' + r['path'])
        else:
            checked += 1
    print('Baseline files verified:', checked, '| missing:', missing, '| failures:', len(errors))
    if errors:
        print('\n'.join(errors[:4]), file=sys.stderr)
        return 1
    packages = ROOT / 'Packages'
    deps = json.loads((packages / 'manifest.json').read_text())['dependencies']
    locked = json.loads((packages / 'packages-lock.json').read_text())['dependencies']
    absent = 0
    for name in ('com.unity.xr.picoxr', 'com.tobii.xr.sdk'):
        entry = deps[name]
        if not entry.startswith('file:../LocalSDKs/') or locked[name]['version'] != entry:
            raise ValueError('Manifest and lock do not agree: ' + name)
        descriptor = packages / entry[5:] / 'package.json'
        if not descriptor.is_file():
            print('Not installed locally:', name)
            absent += 1
            continue
        pkg = json.loads(descriptor.read_text(encoding='utf-8-sig'))
        if pkg.get('name') != name or not pkg.get('version'):
            raise ValueError('Wrong or incomplete local package: ' + name)
        print('Found manifest; independently verify approved build:', name, pkg['version'])
    if absent and args.sdk:
        return 2
    print('Source check only. No package resolution, build, licence or device test.')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as error:
        print('Check stopped:', error, file=sys.stderr)
        sys.exit(1)
