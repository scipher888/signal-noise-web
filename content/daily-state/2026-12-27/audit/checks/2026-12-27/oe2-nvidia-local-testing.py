import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-nvidia-local-testing', 'artifact': 'episode', 'type': 'objection', 'story': 'Nvidia strategy', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'plus local harness testing of Mistral 5 Flash and Nano')
    if not ctx.art_has(r'\bCopes\b[^.!?]{0,180}\b(?:tested|benchmarked|ran|test(?:s|ing)?)\b'):
        return ctx.fail('framing', q, 'Distinguish Copes’s own harness testing from Huang’s roadmap.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
