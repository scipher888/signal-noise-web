import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-rounded-bug-cost', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'its three-dollar bug-fixing cost'}


def check(ctx):
    q = ctx.find('pawelhuryn', r'DeepSeek V4\.1 Flash 1214 \(max\): 49 for \$3\.25\b')
    return ctx.fail('pawelhuryn', q, 'The figure is $3.25; the claim gives $3 without an approximation qualifier.') if q else ctx.need('pawelhuryn', None, 'Verify the cost.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
