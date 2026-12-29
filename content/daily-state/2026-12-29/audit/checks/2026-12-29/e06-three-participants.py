import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-three-participants', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'an open-versus-closed clash featuring Edward Snowden, Geoffrey Hinton, and a DeepSeek engineer'}


def check(ctx):
    q = ctx.find('ezradulis', r'Edward Snowden says ChatGPT.*closed-weight AI developers')
    if q and ctx.find('snowden', r'Hinton fears an AI.*wants open weights banned') and ctx.find('snowden2', r'DeepSeek engineer Liu Shengyu reflects'):
        return ctx.ok('ezradulis', q, 'The three snapshots document separate contributions, not a direct exchange.')
    return ctx.need('ezradulis', q, 'Need evidence for all three contributions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
