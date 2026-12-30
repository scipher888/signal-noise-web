import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-extreme-line', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude constitution', 'quote': 'an extreme line disappears'}


def check(ctx):
    return ctx.need('wallyrashid', ctx.find('wallyrashid', r'on Dec\. 21, Anthropic released a new constitution with the line removed'), 'Extreme is evaluative; independently verifying removal requires the prior text.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
