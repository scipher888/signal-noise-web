import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-alpoge-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Anthropic researcher Levent Alpoge'}


def check(ctx):
    return ctx.require('mtslive', r'Anthropic researcher Levent Alpoge|Levent Alpoge,.*researcher at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
