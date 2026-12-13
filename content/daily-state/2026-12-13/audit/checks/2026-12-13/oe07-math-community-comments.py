import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe07-math-community-comments', 'artifact': 'episode', 'type': 'objection', 'story': 'AI math manuscripts', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'individual comments reflect unverified participant assessments')
    if not ctx.art_has(r'(?:Hacker News|community|participant)[^.!?]*(?:unverified|not independently verified|not peer review|not peer[- ]reviewed)|unverified (?:community|participant|Hacker News)'):
        return ctx.fail('framing', q, 'Distinguish community comments from verified assessments or peer review.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
