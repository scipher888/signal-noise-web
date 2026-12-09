import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-excess-access', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic Authorization', 'quote': 'agents inherit far more access than a single task needs'}


def check(ctx):
    q = ctx.find('anthropic', r'Agents often get more access than they need')
    if q: return ctx.fail('anthropic', q, 'The source says often more, not far more, and does not quantify excess against a single task.')
    return ctx.need('anthropic', None, 'Need evidence for the magnitude of excess access.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
