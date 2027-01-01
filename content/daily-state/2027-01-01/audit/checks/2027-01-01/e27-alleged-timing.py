import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-alleged-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic privacy', 'quote': 'allegedly after deletion confirmation'}


def check(ctx):
    return ctx.require('tony_davis_x', r'occurring AFTER the deletion confirmation', r'post-deletion timing are self-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
