import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-anthropic-dispute', 'artifact': 'episode', 'type': 'objection', 'story': 'Safety departures', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Anthropic disputes the claims')
    if not ctx.art_has(r'Anthropic (?:disputes?|disputed|denies|denied|disagrees? with) (?:the )?(?:claims|allegations)'):
        return ctx.fail('framing', q, 'Carry Anthropic’s dispute of the allegations.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
