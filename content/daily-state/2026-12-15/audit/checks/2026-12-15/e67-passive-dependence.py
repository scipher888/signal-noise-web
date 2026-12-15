import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-passive-dependence', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'Warning against humanity becoming a passive dependent of opaque models'}


def check(ctx):
    return ctx.require('openai22', r'A future where humanity is a well-kept dependent of something more efficient and powerful.*is not a future we should aspire to', r'If we continue to scale model capabilities without preserving our ability to understand and direct their work, we risk becoming stagnant beneficiaries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
