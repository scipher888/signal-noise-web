import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-three-labs', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'all three major closed United States labs'}


def check(ctx):
    q = ctx.find('superalesha2', r'all 3 US closed labs got in line in 19 days')
    if q and ctx.art_has(r'(?:Fateev|superalesha).{0,100}(?:all three|all 3)'):
        return ctx.ok('superalesha2', q)
    return ctx.need('superalesha2', q, 'An X post asserts this grouping; the official source does not establish it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
