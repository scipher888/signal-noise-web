import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-average-monthly', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'averaging roughly thirty dollars monthly'}


def check(ctx):
    return ctx.require('a16z', r'each paying household spends per month \(on average\).*around \$30/month')


if __name__ == '__main__':
    run_cli(CLAIM, check)
