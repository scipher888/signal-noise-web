import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-tool-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Post-quantum audit tool', 'quote': 'peteyburn, released an open-source post-quantum audit skill on GitHub paired with a read-only OpenSSL prober'}


def check(ctx):
    if ctx.absent('peteyburn', r'I published a repo to audit your entire stack for post-quantum cryptography'):
        return ctx.need('peteyburn', None, 'Author’s announcement not found.')
    return ctx.require('pqc2', r'Built by @peteyburn \(0xburn\)', r'Licensed under the MIT License', r'Agent skill \(SKILL\.md\) and read-only OpenSSL 3\.5\+/4\.x prober', note='Repository description and release are author-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
