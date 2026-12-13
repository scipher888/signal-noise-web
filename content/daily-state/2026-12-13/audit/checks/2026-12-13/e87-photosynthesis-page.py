import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-photosynthesis-page', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'a one-page explanation of photosynthesis'}


def check(ctx):
    return ctx.require('open', r'One-page college-level explanation of photosynthesis in plain text')


if __name__ == '__main__':
    run_cli(CLAIM, check)
