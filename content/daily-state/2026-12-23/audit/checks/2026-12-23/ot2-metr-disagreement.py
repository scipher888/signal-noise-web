import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-metr-disagreement', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'subjective risk interpretations remain contested between METR and Anthropic staff')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic (?:staff|researchers).{0,50}(?:disagree|contest|skeptical|counter)|contested between METR and Anthropic') else ctx.fail('framing', q, 'Inconclusive evidence alone does not convey disagreement with Anthropic staff.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
