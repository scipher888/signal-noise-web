import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-archive-range', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'SHA-256 archives of nine to two hundred thirty files'}


def check(ctx):
    return ctx.require('silent', r'Archives \(9 to 37 files\)', r'230 SHA-256 verified files', r'preserved local SHA-256 archives', note='Aggregate range, not the size of any single archive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
