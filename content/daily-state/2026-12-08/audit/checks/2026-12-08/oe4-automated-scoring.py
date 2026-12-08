import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-automated-scoring', 'artifact': 'episode', 'type': 'objection', 'story': 'MIT–Anthropic trial', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'paper quality and effort scores rely on an automated Claude Opus 5\.5 grader')
    if not ctx.art_has(r'(?is)automated Claude Opus (?:5\.5|five point five) grader.{0,100}quality.{0,30}effort'):
        return ctx.fail('framing', q, 'Attribute quality and effort scores to the automated Claude Opus 5.5 grader.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
