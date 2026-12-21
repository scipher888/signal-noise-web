import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-verne-bill', 'artifact': 'episode', 'type': 'number', 'story': 'DeClaude backlash', 'quote': 'nearly six thousand dollars since March 2024'}


def check(ctx):
    return ctx.require('anthropic2', r'Since March of 2024, I.ve spent \$5,945\.90\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
