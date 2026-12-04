import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-calculation-accuracy-gain', 'artifact': 'episode', 'type': 'comparison', 'story': 'MedGemma 2', 'quote': 'a relative ten percent accuracy gain on clinical calculations'}


def check(ctx):
    return ctx.require('medgemma', r'On MedCalc-Bench, a clinical calculation benchmark \(evaluated on the MedCalc-Bench-Verified subset\), MedGemma 2 improves relative accuracy over Gemma 4 by 10% for 26B MoE')


if __name__ == '__main__':
    run_cli(CLAIM, check)
