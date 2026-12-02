import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-biologists-on-x', 'artifact': 'episode', 'type': 'attribution', 'story': 'CellGemma', 'quote': 'as biologists on X noted, virtual screening is a filter rather than a verdict, and every promising cancer compound still has to prove itself in real cells'}


def check(ctx):
    q = ctx.find('googledeepmind', r'Virtual screening is a filter, not a verdict')
    return ctx.need('googledeepmind', q, 'The reply supports the filter analogy, but the snapshot does not establish that its author is a biologist or attribute the universal cancer-compound claim to biologists on X.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
