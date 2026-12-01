import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-social-norms-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI in multiplayer firms', 'quote': 'AI teammates missed workplace social norms across more than twenty teams'}


def check(ctx):
    q = ctx.find('mollick', r'placed an AI teammate on more than 20 real teams for five months')
    if q:
        return ctx.fail('mollick', q, 'More than 20 is the deployment count, not a count of teams where social-norm failures were observed.')
    return ctx.need('mollick', None, 'Verify the team count and the scope of the reported failures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
