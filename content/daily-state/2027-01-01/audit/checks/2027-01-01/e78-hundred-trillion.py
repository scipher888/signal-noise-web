import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-hundred-trillion', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'trained on one hundred trillion tokens'}


def check(ctx):
    return ctx.require('spacexsi', r'Grok 5 is .*trained on 100 trillion tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
