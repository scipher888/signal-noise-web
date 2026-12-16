import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-goodhart', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent scaling', 'quote': "Goodhart's Law punishes organizations that mistake message volume for verified progress"}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'the volume of messages and new code almost certainly overstates how much more productive agents are'), 'Interpretive application of Goodhart’s Law.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
