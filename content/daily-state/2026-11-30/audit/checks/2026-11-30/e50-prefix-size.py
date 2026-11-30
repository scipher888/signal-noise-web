import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-prefix-size', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': 'On wake, Dreamscape deterministically builds an eight-thousand-token prefix from SSD'}


def check(ctx):
    return ctx.support_or_contradict('selune', r'Deterministic 8,?000-token canonical prefix assembly from SSD', r'Deterministic 8,192-token canonical prefix assembly from SSD', 'The unqualified size is 8,192, not 8,000.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
