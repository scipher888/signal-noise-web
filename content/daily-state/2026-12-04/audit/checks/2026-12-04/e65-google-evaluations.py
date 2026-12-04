import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-google-evaluations', 'artifact': 'episode', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': "In Google's evaluations against base Gemma 4"}


def check(ctx):
    return ctx.require('medgemma', r'We evaluated MedGemma 2 across several representative tool-use workflows', r'Performance comparison of MedGemma 2 and Gemma 4 \(E4B and 26B MoE\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
