import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-graczyk-attribution', 'artifact': 'episode', 'type': 'objection', 'story': 'Graczyk oversight clash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Tech-culture report quoting Michael Graczyk.s deleted X reply')
    if not ctx.art_has(r'(?:personal views|speaks (?:only )?for himself|not (?:Anthropic|company|corporate) (?:policy|doctrine)|not speaking for Anthropic)'):
        return ctx.fail('framing', q, 'Distinguish the employee’s personal posts from Anthropic policy.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
