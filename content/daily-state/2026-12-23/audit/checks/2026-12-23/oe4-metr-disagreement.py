import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-metr-disagreement', 'artifact': 'episode', 'type': 'objection', 'story': 'METR Anthropic audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'subjective risk interpretations remain contested between METR and Anthropic staff')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic researchers (?:countered|disagreed|were more skeptical)|METR.{0,80}Anthropic.{0,50}(?:disagree|contest)') else ctx.fail('framing', q, 'Carry the disagreement over risk interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
