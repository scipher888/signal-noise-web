import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot05-math-peer-review', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI math manuscripts', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not peer-reviewed or independently verified')
    if not ctx.art_has(r'not (?:yet )?peer[- ]reviewed|before peer review|without peer review|\bunreviewed (?:preprints|manuscripts)\b'):
        return ctx.fail('framing', q, 'Explicitly disclose the lack of peer review.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
