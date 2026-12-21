import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-valuation', 'artifact': 'episode', 'type': 'number', 'story': 'DeClaude backlash', 'quote': 'now valued above two trillion dollars'}


def check(ctx):
    q = ctx.find('anthropic', r'On Friday.*market capitalization closed above \$2 trillion')
    return ctx.need('anthropic', q, 'This is Friday’s closing market capitalization; check whether “now” denotes that latest close.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
