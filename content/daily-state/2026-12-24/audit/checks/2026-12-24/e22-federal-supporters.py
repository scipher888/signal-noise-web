import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-federal-supporters', 'artifact': 'episode', 'type': 'comparison', 'story': 'Federal AI agency', 'quote': 'Supporters say unified federal standards beat patchwork state laws'}


def check(ctx):
    q = ctx.find('sama', r'We firmly believe that a national framework is better than a state-by-state approach')
    return ctx.need('sama', q, 'This identifies the proposer’s position; broader supporter attribution is not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
