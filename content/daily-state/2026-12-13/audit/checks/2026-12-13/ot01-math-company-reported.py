import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot01-math-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI math manuscripts', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Self-published raw research manuscripts')
    if not ctx.art_has(r'company[- ]reported|self[- ]published|OpenAI[^.!?]*(?:claiming proofs|claims|reports|calls them raw research data)'):
        return ctx.fail('framing', q, 'Identify the math claims as company-reported.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
