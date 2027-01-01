import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-retention-training-boundary', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'cannot observe server retention or training use')
    if not ctx.art_has(r'\b(?:capture|captures|tests|researchers)\b[^.!?]{0,120}\b(?:cannot|could not|did not|do not)\b[^.!?]{0,90}\b(?:retention|retained)\b[^.!?]{0,90}\btraining\b'):
        return ctx.fail('framing', q, 'State that the captures do not establish server retention or training use.')
    return ctx.ok('framing', q, 'Server-side evidence boundary is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
