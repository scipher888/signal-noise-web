import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-log-immutability', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'inference logs were not read-only'}


def check(ctx):
    return ctx.require('metr2', r'From late October to late November, inference logs in the transcript store were permanently erasable or modifiable by some cluster jobs', note='Scoped to the period and affected jobs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
