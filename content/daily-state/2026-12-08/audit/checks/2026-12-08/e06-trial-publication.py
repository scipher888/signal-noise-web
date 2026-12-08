import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-trial-publication', 'artifact': 'episode', 'type': 'attribution', 'story': 'MIT–Anthropic trial', 'quote': 'On December 7th, MIT and Anthropic researchers published a six-month randomized controlled trial of quantitative social scientists'}


def check(ctx):
    q = ctx.find('anthropic', r'Published\s*Dec\s+7,\s+2026')
    f = ctx.find('framing', r'Preregistered randomized controlled trial by Anthropic and MIT researchers')
    d = ctx.find('anthropic', r'results of the trial.*over the six months')
    p = ctx.find('anthropic', r'targeting quantitative social scientists actively engaged in research')
    if q and f and d and p:
        return ctx.ok('anthropic', q, 'Attribution: ' + f + ' Duration: ' + d + ' Population: ' + p)
    return ctx.need('anthropic', q, 'Verify publication date, research team, duration, and population.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
