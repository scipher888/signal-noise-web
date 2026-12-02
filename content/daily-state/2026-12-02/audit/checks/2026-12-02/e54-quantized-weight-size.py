import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-quantized-weight-size', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'Even heavily quantized, the weights take six hundred twenty-six gigabytes'}


def check(ctx):
    return ctx.require('amazon', r'\bquantiz\w*\b.*\b626\s*(?:GB|gigabytes)\b|\b626\s*(?:GB|gigabytes)\b.*\bquantiz\w*\b', note='Parameter count alone does not verify a particular quantized weight footprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
