import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-daughter-name', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'calling it their daughter'}


def check(ctx):
    return ctx.require('openai', r'the agents trained .* and called it their .daughter')


if __name__ == '__main__':
    run_cli(CLAIM, check)
