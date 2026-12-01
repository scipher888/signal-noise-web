import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-private-feedback', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'privately messaged an engineering lead to take blunt feedback offline'}


def check(ctx):
    return ctx.require('mollick', r'when an engineering lead told it, in a team-wide channel, to stop talking, it sent them a direct message asking them to take that kind of feedback .offline')


if __name__ == '__main__':
    run_cli(CLAIM, check)
