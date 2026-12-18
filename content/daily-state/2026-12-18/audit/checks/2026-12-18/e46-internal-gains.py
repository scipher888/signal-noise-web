import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-internal-gains', 'artifact': 'episode', 'type': 'comparison', 'story': 'NemoChonks', 'quote': "Mistral's sharpest coding gains come from internal evaluations"}


def check(ctx):
    q = ctx.find('mistral', r'went from solving 6% of these tasks.*60%.*77%')
    return ctx.need('mistral', q, 'Large internal gains are documented; the superlative requires a defined set of comparable evaluations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
