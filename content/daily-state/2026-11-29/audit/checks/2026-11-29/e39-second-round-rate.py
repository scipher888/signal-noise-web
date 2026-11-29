import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-second-round-rate', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': 'Two rounds of proxy-guided prompt revisions raised the miss rate to 6.4 percent'}


def check(ctx):
    return ctx.require('uk2', r'feedback from a different monitor before giving it to the agent', r'(?:second round.*6\.4%|6\.4%.*(?:second round|two rounds))', note='Most improvement coming after the second round does not verify 6.4%.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
