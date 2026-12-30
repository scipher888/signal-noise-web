import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-zero-retention', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic retention terms', 'quote': 'zero-retention'}


def check(ctx):
    return ctx.require('anthropic2', r'Eligible enterprises can keep their previous terms for internal use', r'Enterprise Frontier Safeguards can be compatible with zero data retention')


if __name__ == '__main__':
    run_cli(CLAIM, check)
