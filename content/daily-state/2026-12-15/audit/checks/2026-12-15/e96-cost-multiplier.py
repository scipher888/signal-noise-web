import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-cost-multiplier', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'thirteen-to-seventeen-times lower costs than closed rivals'}


def check(ctx):
    q = ctx.find('0xdierich', r'13x to 17x cheaper \(up to 94% less\)')
    return ctx.need('0xdierich', q, 'The post does not tie the endpoints to specific cost baselines; it does not establish a general closed-rival multiplier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
