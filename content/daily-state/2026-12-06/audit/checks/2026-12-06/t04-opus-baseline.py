import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-opus-baseline', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI self-replication', 'quote': '6 percent for Opus 4'}


def check(ctx):
    return ctx.require('framing', r'Opus 4(?!\d|\.\d).*?(?<![\d.])6\s*(?:%|percent)', note='No supplied baseline result for Opus 4.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
