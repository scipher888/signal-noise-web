import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-later-papers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MIT–Anthropic trial', 'quote': 'extra papers may still arrive later'}


def check(ctx):
    return ctx.require('anthropic', r'possible that these researchers will submit or post more papers in later periods')


if __name__ == '__main__':
    run_cli(CLAIM, check)
