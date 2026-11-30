import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-ssd-memory', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Selune', 'quote': 'SSD-authoritative memory'}


def check(ctx):
    return ctx.require('selune', r'authoritative SQLite database \(WAL, synchronous=FULL\) on SSD')


if __name__ == '__main__':
    run_cli(CLAIM, check)
