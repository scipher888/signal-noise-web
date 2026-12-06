import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-erdil-x-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI geopolitics', 'quote': 'On X, Erdil warned that if Beijing believes Washington plans an offensive superintelligence monopoly, China has an incentive to strike American data centers and power plants.'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'forecasts and strategic claims remain unverified opinions'), 'No Erdil X post is supplied to verify the attribution or the conditional prediction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
