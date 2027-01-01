import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-retention-training-boundary', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Git diff uploads', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'cannot observe server retention or training use')
    if not ctx.art_has(r'\b(?:capture|captures|tests|reports)\b[^.!?]{0,100}\b(?:cannot|could not|did not|do not)\b[^.!?]{0,85}\b(?:retention|retained)\b[^.!?]{0,80}\btraining\b'):
        return ctx.fail('framing', q, 'Distinguish observed uploads from unobserved retention and training use.')
    return ctx.ok('framing', q, 'Evidence boundary is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
