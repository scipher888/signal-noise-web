import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-sift-training-attribution', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Claude title sharing', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'deletion work and non-training assurances are company-reported')
    return ctx.ok('framing', q) if ctx.art_has(r'Sift (?:assured|told).{0,85}(?:not used for training|not using.{0,35}for training|isn.t using.{0,35}for training)') else ctx.fail('framing', q, 'Attribute the non-training assurance to Sift as reported by Anthropic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
