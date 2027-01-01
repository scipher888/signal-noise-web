import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-synthetic-reproduction', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Git diff uploads', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'corroborates Mooth.s macOS findings with synthetic credential-format tests')
    if not ctx.art_has(r'\b(?:synthetic|fake|inert) (?:files|fixtures|keys|credentials|credential[- ]format tests)\b'):
        return ctx.fail('framing', q, 'Qualify the cited GitHub reproduction as synthetic testing.')
    return ctx.ok('framing', q, 'Synthetic test scope is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
