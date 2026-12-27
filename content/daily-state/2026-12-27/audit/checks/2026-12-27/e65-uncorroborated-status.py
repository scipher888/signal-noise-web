import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-uncorroborated-status', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'uncorroborated claims of Claude Code data theft and destroyed books'}


def check(ctx):
    q = ctx.find('sovereignbrah', r'unverified IP-theft allegation')
    b = ctx.find('xh_lee23', r'spine-cut, scanned, and destroyed the books')
    if q and b and ctx.absent('ant', r'spine-cut|destroyed the books|Claude Code data theft'):
        return ctx.ok('sovereignbrah', q, 'Book allegation appears in X commentary, not corroborated in the supplied news report: ' + b)
    return ctx.need('sovereignbrah', q, 'Review whether either allegation is independently corroborated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
