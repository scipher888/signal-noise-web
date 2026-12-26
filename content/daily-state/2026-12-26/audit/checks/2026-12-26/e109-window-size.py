import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-window-size', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'a one-million-token window'}


def check(ctx):
    return ctx.require('ling', r'1M-token context window')


if __name__ == '__main__':
    run_cli(CLAIM, check)
