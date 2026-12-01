import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-company-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI in multiplayer firms', 'quote': 'fifty-eight companies'}


def check(ctx):
    return ctx.require('mollick', r'Anthropic interviewed people at 58 companies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
