import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-strict-metric', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'Strict pass at one on multi-file administrative operations'}


def check(ctx):
    return ctx.require('gemini4', r'On administrative and multi-file benchmarks, strict all-or-nothing pass@1 masked high accuracy on individual sub-checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
