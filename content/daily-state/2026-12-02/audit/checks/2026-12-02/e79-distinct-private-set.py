import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-distinct-private-set', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'a separate private set'}


def check(ctx):
    return ctx.require('nmatt0', r'In my simple unscientific test case', r'In my larger private benchmark set')


if __name__ == '__main__':
    run_cli(CLAIM, check)
