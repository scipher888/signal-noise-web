import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-retention-days', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic retention terms', 'quote': 'retain prompts and outputs for 30 days'}


def check(ctx):
    return ctx.require('anthropic2', r'keeps your prompts and outputs for 30 days')


if __name__ == '__main__':
    run_cli(CLAIM, check)
