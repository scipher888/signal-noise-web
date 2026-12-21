import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-huang-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'CEO Jensen Huang warning that keeping everything proprietary makes research and innovation hard'}


def check(ctx):
    return ctx.require('anthropic', r'video of CEO Jensen Huang', r'If everything is proprietary, it.s hard to do research and it.s hard to innovate on top of.*Huang said')


if __name__ == '__main__':
    run_cli(CLAIM, check)
