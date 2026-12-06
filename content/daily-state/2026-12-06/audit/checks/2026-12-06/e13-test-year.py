import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-test-year', 'artifact': 'episode', 'type': 'number', 'story': 'Self-sustaining agents', 'quote': '2023 Modern Turing Test'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'I proposed this approach back in 2023', r'I called it The Modern Turing Test')


if __name__ == '__main__':
    run_cli(CLAIM, check)
