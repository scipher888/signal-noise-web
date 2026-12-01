import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-over-half-denominator', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI in multiplayer firms', 'quote': 'over half of AI uses'}


def check(ctx):
    return ctx.require('mollick', r'over half of the uses of AI they heard about paid off as more output', note='The figure is scoped by the takeaway’s Anthropic interviews, not a population estimate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
