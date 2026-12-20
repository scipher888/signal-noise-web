import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-leading-coefficient', 'artifact': 'episode', 'type': 'qualifier', 'story': 'BSD preprint', 'quote': 'the leading coefficient stays undetermined in general'}


def check(ctx):
    return ctx.require('openai', r'The rank equality leaves the leading coefficient undetermined in general')


if __name__ == '__main__':
    run_cli(CLAIM, check)
