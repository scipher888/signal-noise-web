import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-lab-validation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'CellGemma', 'quote': 'every promising cancer compound still has to prove itself in real cells'}


def check(ctx):
    return ctx.require('deepmind', r'In Silico Compound Screening:.*prioritize lead compounds prior to in vitro testing', r'All biological hypotheses and candidate targets should be independently validated in laboratory settings', note='This supports experimental confirmation of screening hits, not clinical efficacy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
