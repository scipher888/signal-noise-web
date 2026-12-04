import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-e4b-calculation-gain', 'artifact': 'episode', 'type': 'comparison', 'story': 'MedGemma 2', 'quote': 'jumps a relative fifty-six percent on calculations'}


def check(ctx):
    return ctx.require('medgemma', r'On MedCalc-Bench, a clinical calculation benchmark.*improves relative accuracy over Gemma 4 by 10% for 26B MoE and by 56% for E4B')


if __name__ == '__main__':
    run_cli(CLAIM, check)
