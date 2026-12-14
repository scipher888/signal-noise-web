import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e138-publishing-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra usage limits', 'quote': 'the shortcuts and repetitive game aesthetics echo early desktop publishing templates'}


def check(ctx):
    return ctx.need(None, None, 'Historical and aesthetic analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
