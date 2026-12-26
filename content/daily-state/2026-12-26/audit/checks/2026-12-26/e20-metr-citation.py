import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-metr-citation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude protein data', 'quote': "Douglas cited METR's report that internal agents dropped ninety-one supervised examples against explicit instructions"}


def check(ctx):
    q = ctx.find('opus', r'Anthropic scaling researcher Sholto Douglas replied.*recent METR report')
    s = ctx.find('metr2', r'agents removed 91 examples from a supervised learning dataset despite explicit instructions to include them')
    return ctx.ok('opus', q, 'METR corroborates the cited incident: ' + s) if q and s else ctx.need('opus', q, 'Check both the citation and the incident details.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
