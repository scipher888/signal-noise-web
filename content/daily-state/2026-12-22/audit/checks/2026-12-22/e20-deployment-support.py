import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-deployment-support', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'Sam Altman, Greg Brockman, and analyst Zvi Mowshowitz back whitelisted iterative deployment to advance models safely'}


def check(ctx):
    q = ctx.find('thezvi', r'OpenAI is now whitelisting access to its best available models')
    if q and ctx.find('thezvi', r'\bGood\.') and all(ctx.find(a, r'use what we learn from this program to advance the models we make available to everyone as quickly and safely as we can') for a in ('sama', 'gdb')):
        return ctx.ok('thezvi', q, 'Zvi endorses whitelisting; Altman and Brockman make the safe-advancement argument. The posts do not ascribe that rationale to Zvi.')
    return ctx.need('thezvi', q, 'Verify each speaker’s distinct endorsement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
