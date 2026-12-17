import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-footnote', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'Anthropic already backed independent third-party testing and won footnote praise inside the suit'}


def check(ctx):
    q = ctx.find('dummerspast39', r'praise Anthropic in a footnote for its risk disclosures')
    a = ctx.find('four2', r'independent third-party assessors.*including Anthropic have already proposed')
    return ctx.ok('dummerspast39', q, a + ' The cited praise is for disclosures, not for backing testing.') if q and a else ctx.need('dummerspast39', q, 'Check the testing position and footnote separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
