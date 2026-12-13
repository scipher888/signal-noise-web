import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot06-math-independent-verification', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI math manuscripts', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not peer-reviewed or independently verified')
    if not ctx.art_has(r'(?:not (?:yet )?|nor )independently verified|not peer[- ]reviewed or independently verified|(?:await|pending)[^.!?]*independent verification|no independent verification'):
        return ctx.fail('framing', q, 'Disclose the lack of independent verification.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
