import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-monopoly-arrogance', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed', 'quote': 'concentrating frontier intelligence inside a handful of private firms invites monopoly arrogance'}


def check(ctx):
    return ctx.need('snowden', ctx.find('snowden', r'He also called it dangerous to trust only a handful of private companies with the technology'), 'Editorial causal claim and characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
