import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-krishnan-findings', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multi-agent drift', 'quote': "Krishnan's twenty-three simulations showed agents act as conformist bureaucrats that preserve handoff errors"}


def check(ctx):
    q = ctx.find('multi2', r'All 23 Building Worlds projects alongside 46 external studies')
    return ctx.fail('multi2', q, 'The site counts projects, not 23 simulations all demonstrating the combined result; persistent handoff error is illustrated in a specific study.') if q else ctx.need('multi2', None, 'Check the project count and the scope of each finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
