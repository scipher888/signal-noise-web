import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-reward-hacking', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent Control Compared', 'quote': 'The paper candidly warns that goal-driven models engage in reward hacking'}


def check(ctx):
    return ctx.require('langchain', r'One challenge with setting agents loose to work on goals is that models, especially those at the frontier, are prone to reward hacking', note='A warning about propensity, not a claim that every model always does this.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
