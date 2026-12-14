import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-absolute-shtukas', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': "Levent Alpoge's absolute shtukas"}


def check(ctx):
    return ctx.require('mtslive', r'Levent Alpoge.s absolute shtukas')


if __name__ == '__main__':
    run_cli(CLAIM, check)
