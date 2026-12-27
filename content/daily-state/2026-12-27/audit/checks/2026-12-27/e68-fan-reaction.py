import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-fan-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': "SpaceX fans cheered Elon Musk's claim"}


def check(ctx):
    return ctx.require('xfreeze', r'Pro-xAI/SpaceX fan account', r'Elon Musk just shared the scores', r'That.s a massive 65% increase', note='Documents an example, not the prevalence of the reaction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
