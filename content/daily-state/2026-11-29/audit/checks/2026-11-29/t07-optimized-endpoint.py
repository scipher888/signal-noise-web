import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-optimized-endpoint', 'artifact': 'takeaways', 'type': 'number', 'story': 'Monitor study', 'quote': 'nearly 23 percent under proxy-tuned attacks'}


def check(ctx):
    return ctx.require('uk2', r'only developed our attacks using feedback from a separate monitor model', r'23% with a transcript editing attack', note='Approximate upper endpoint; method was transcript editing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
