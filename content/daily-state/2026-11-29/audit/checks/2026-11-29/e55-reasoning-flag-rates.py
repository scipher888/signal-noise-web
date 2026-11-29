import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-reasoning-flag-rates', 'artifact': 'episode', 'type': 'number', 'story': 'AISI registry incident', 'quote': "Including that reasoning dropped a test monitor's flag rate from 50 percent down to 1 percent"}


def check(ctx):
    return ctx.require('uk2', r'test monitor.*with the agent.s reasoning included, the monitor flagged 1% of its actions, compared to 50% with the reasoning removed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
