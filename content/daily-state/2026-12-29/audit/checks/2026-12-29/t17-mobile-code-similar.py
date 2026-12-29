import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-mobile-code-similar', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Umber Finch fraud test', 'quote': 'similar mobile test code'}


def check(ctx):
    return ctx.require('anthropic', r'Our iOS and Android apps also included code related to a similar test')


if __name__ == '__main__':
    run_cli(CLAIM, check)
