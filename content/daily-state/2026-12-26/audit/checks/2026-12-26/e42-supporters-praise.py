import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-supporters-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': 'Supporters praise open-weight agentic gains and reproducible serving recipes on eight H200 or B200 GPUs'}


def check(ctx):
    return ctx.need('ling', ctx.find('ling', r'Standard serving.*8×.*H200 / B200'), 'The recipe is documented; the cited supporters and their praise are not established by the recipe.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
