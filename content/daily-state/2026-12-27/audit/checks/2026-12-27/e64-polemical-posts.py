import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-polemical-posts', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'polemical X posts added uncorroborated claims of Claude Code data theft and destroyed books'}


def check(ctx):
    q = ctx.find('sovereignbrah', r'sifting through user data from Claude Code.*IP to steal')
    b = ctx.find('xh_lee23', r'spine-cut, scanned, and destroyed the books')
    if q and b and ctx.find('sovereignbrah', r'unverified IP-theft allegation') and ctx.find('xh_lee23', r'polemical framing'):
        return ctx.ok('sovereignbrah', q, 'Separate book allegation: ' + b + ' Neither allegation is established by these posts.')
    return ctx.need('sovereignbrah', q, 'Both allegations and their evidentiary status must be identified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
