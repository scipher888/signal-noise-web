import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-five-after', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic privacy', 'quote': 'five allegedly after deletion confirmation'}


def check(ctx):
    return ctx.require('tony_davis_x', r'5 occurring AFTER the deletion confirmation', r'post-deletion timing are self-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
