import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe12-river-post-training', 'artifact': 'episode', 'type': 'objection', 'story': 'River one', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'post-training is not yet shipped')
    if not ctx.art_has(r'\b(?:base weights only|base model only|not yet post-trained|before (?:instruction tuning|post-training))\b|\bpost[- ]train\w*\b[^.!?]{0,70}\b(?:not yet (?:released|shipped)|planned|in progress)\b|\bplanning post-training\b'):
        return ctx.fail('framing', q, 'Distinguish the released base weights from post-training that has not shipped.')
    return ctx.ok('framing', q, 'The base versus post-training distinction is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
