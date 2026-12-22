import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-effort', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic Claude', 'quote': 'at extra-high effort'}


def check(ctx):
    return ctx.require('anthropic', r'FrontierCode 2\.0 Main57\.6%Xhigh effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
