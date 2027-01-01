import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-nine-titles', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic privacy', 'quote': 'nine carrying private chat titles and links'}


def check(ctx):
    return ctx.require('tony_davis_x', r'9 containing private chat titles and URLs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
