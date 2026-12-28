import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-gemini-company', 'artifact': 'episode', 'type': 'objection', 'story': 'Gemini cryptanalysis safeguards', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Official Google DeepMind policy and safety blog post')
    if not ctx.art_has(r'company.reported|(?:Google )?DeepMind (?:announced|said|wrote|reported|acknowledged)|according to (?:Google )?DeepMind'):
        return ctx.fail('framing', q, 'Identify DeepMind as the source for the policy and rollout.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
