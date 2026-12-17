import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-different-dates', 'artifact': 'episode', 'type': 'objection', 'story': 'Requesty benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'different run dates across leaderboard entries')
    return ctx.ok('framing', q) if ctx.art_has(r'differ(?:ent|ing) (?:run |serving )?dates|(?:models|entries) (?:were )?run on different dates') else ctx.fail('framing', q, 'Disclose differing run dates.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
