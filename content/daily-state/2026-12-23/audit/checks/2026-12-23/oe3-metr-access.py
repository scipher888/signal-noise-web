import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-metr-access', 'artifact': 'episode', 'type': 'objection', 'story': 'METR Anthropic audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent third-party embedded assessment by METR with broad internal Anthropic access')
    present = ctx.art_has(r'METR.{0,70}embedded|embedded.{0,70}METR') and ctx.art_has(r'external auditors|independent (?:audit|assessment)|third.party') and ctx.art_has(r'broad (?:internal )?access|over one hundred million transcripts.{0,30}Slack logs')
    return ctx.ok('framing', q) if present else ctx.fail('framing', q, 'Describe the independent embedded assessment and breadth of internal access.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
