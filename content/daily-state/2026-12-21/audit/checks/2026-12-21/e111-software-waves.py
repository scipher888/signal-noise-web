import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-software-waves', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': 'Early software waves always show steep high-end willingness to pay among power users, then consolidate around affordable defaults'}


def check(ctx):
    return ctx.need('a16z', ctx.find('a16z', r'growth/price tradeoffs'), 'The source covers consumer AI, not a universal historical pattern across software markets.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
