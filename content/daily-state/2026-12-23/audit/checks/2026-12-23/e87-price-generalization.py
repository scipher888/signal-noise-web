import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-price-generalization', 'artifact': 'episode', 'type': 'number', 'story': 'Mistral Discovery', 'quote': 'fifty-dollar queries'}


def check(ctx):
    return ctx.support_or_contradict('mistral', r'\$50 per query', r'both earned a perfect 42/42, for less than \$1 for Flash versus \$51 for Claude', 'A reported IMO evaluation cost is not a general per-query price.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
