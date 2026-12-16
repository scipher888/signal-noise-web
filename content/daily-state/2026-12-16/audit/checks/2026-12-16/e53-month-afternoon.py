import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-month-afternoon', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent scaling', 'quote': 'work taking a month now takes an afternoon'}


def check(ctx):
    q = ctx.find('anthropic', r'agents in October couldn’t have done March’s exact projects in an afternoon')
    return ctx.fail('anthropic', q, 'The comparison is estimated aggregate throughput, not time to finish the same projects.') if q else ctx.need('anthropic', None, 'Check whether the comparison is like-for-like.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
