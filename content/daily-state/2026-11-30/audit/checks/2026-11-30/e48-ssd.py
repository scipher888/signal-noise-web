import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-ssd', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': "Its Dreamscape engine stores each workspace's authoritative SQLite database on solid-state storage"}


def check(ctx):
    return ctx.require('selune', r'every workspace.s authoritative SQLite database \(WAL, synchronous=FULL\) on SSD')


if __name__ == '__main__':
    run_cli(CLAIM, check)
