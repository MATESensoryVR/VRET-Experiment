#!/usr/bin/env python3
"""Initial-import gate: inspect staged blobs, not just paths or the working tree."""
import csv
import hashlib
import io
import re
import subprocess as sp
import sys


def git(*args):
    return sp.check_output(['git', *args])


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check():
    listing = git('ls-files', '-s', '-z').decode().split('\0')
    files = {}
    for item in filter(None, listing):
        meta, name = item.split('\t', 1)
        mode, oid, stage = meta.split()
        require(mode == '100644' and stage == '0', 'Symlink, executable or unresolved index entry')
        files[name] = oid
    inventory = 'docs/SOURCE_INVENTORY.tsv'
    rows = list(csv.DictReader(io.StringIO(git('cat-file', 'blob', files[inventory]).decode()), delimiter='\t'))
    allowed = {r['path']: r for r in rows if r['policy'] == 'git'}
    require(len(allowed) == 130 and len(rows) == 2756, 'Inventory policy changed')
    require(set(allowed) <= files.keys(), 'Baseline source missing')
    safe = {'.gitattributes', '.gitignore', 'AGENTS.md', 'CHANGELOG.md', 'README.md',
            '.github/pull_request_template.md', 'examples/synthetic_data/README.md',
            'examples/synthetic_data/example.csv', 'tools/check_source.py', 'tools/check_index.py', inventory}
    safe.update('docs/'+n+'.md' for n in ('UNITY_PROJECT_AUDIT','INSTALLATION_GUIDE',
        'HARDWARE_REQUIREMENTS','EXPERIMENTAL_PROTOCOL','EYE_TRACKING_IMPLEMENTATION',
        'DATA_DICTIONARY','VALIDATION_PROTOCOL','TROUBLESHOOTING','REPOSITORY_UPLOAD_REPORT'))
    require(set(files) == safe | set(allowed), 'Unexpected or missing staged path')
    count, total, lfs = 0, 0, 0
    for name, oid in files.items():
        blob = git('cat-file', 'blob', oid)
        total += len(blob)
        require(len(blob) < 50 * 1024**2, 'Large ordinary blob')
        if name in allowed:
            row = allowed[name]
            if row['storage'] == 'lfs':
                pointer = 'version https://git-lfs.github.com/spec/v1\noid sha256:{}\nsize {}\n'.format(row['sha256'],row['bytes'])
                require(blob == pointer.encode(), 'LFS mismatch')
                count += 1
                lfs += int(row['bytes'])
            else:
                require(hashlib.sha256(blob).hexdigest() == row['sha256'], 'Source changed after review')
        require(not re.search(rb'-----BEGIN [\w ]{0,30}PRIVATE KEY|(?:gh[pousr]_|github_pat_|AKIA|sk-)[A-Za-z0-9_\-]{16,}|(?:/U[s]ers/|/h[o]me/|[A-Za-z]:[\\/]Users[\\/])[^/\r\n ]{1,80}[\\/]', blob), 'Possible private material')
        require(not re.search(rb'(?im)^[ \t"]*(?:ps4Passcode|appID|access_token|organizationId|cloudProjectId|api[_-]?key|password|client_secret|deviceSN|licenseKey)["\x27]?[ :\t=]+["\x27]?[^\s"{}\x27\[\],]{3,}', blob), 'Populated private field')
        if name == 'examples/synthetic_data/example.csv':
            require(hashlib.sha256(blob).hexdigest() == '3110cbba7926d0f0c486ad40aa8d0303ea07bf66851032f6f0a429448ec10b1f', 'Synthetic fixture changed')
    require(count == 7 and lfs == 1999713, 'Unexpected LFS set')
    print(f'Index: {len(files)} files; {total} staged bytes including {count} pointers; {lfs} LFS bytes')


if __name__ == '__main__':
    try:
        check()
    except (ValueError, KeyError, sp.CalledProcessError) as err:
        print('Initial import blocked:', type(err).__name__, str(err) if type(err) is ValueError else 'Invalid index', file=sys.stderr)
        sys.exit(1)
