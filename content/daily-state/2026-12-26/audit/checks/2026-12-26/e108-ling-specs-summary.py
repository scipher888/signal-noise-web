import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-ling-specs-summary', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ling-3.3-flash', 'quote': 'an MIT-licensed sparse mixture-of-experts model with a one-million-token window and lower hallucination rates'}


def check(ctx):
    return ctx.require('ling', r'License:\s*mit\b', r'mixture-of-experts model with 560B total parameters and 25B active per token', r'1M-token context window', r'On AA-Omniscience, it reduces the hallucination rate by 40%', note='Hallucination reduction is model-card-reported and benchmark-specific.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
