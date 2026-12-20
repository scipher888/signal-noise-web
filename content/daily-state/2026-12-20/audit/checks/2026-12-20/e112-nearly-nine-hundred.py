import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-nearly-nine-hundred', 'artifact': 'episode', 'type': 'number', 'story': 'BSD preprint', 'quote': 'A nearly nine-hundred-page manuscript on a Millennium Prize problem'}


def check(ctx):
    return ctx.require('haleeeemahh', r'896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture', r'one of the seven \$1,000,000 Millennium Prize Problems', note='896 is nearly 900. The page count is X-reported; “on” does not imply the full problem was solved.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
