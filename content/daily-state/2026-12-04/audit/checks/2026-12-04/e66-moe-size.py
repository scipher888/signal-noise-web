import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-moe-size', 'artifact': 'episode', 'type': 'number', 'story': 'MedGemma 2', 'quote': 'the twenty-six billion parameter Mixture-of-Experts build'}


def check(ctx):
    return ctx.require('medgemma', r'26-billion-parameter Mixture-of-Experts model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
