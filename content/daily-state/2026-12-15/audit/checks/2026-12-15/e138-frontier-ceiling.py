import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e138-frontier-ceiling', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'GPT-6.3 Astra still owns the frontier ceiling'}


def check(ctx):
    q = ctx.find('pawelhuryn', r'GPT-6\.3 Astra \(max\): 64\.7 for \$27\.16\b')
    return ctx.fail('pawelhuryn', q, 'A lead in one developer’s table does not establish a frontier-wide ceiling.') if q else ctx.need('pawelhuryn', None, 'Verify the comparison scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
