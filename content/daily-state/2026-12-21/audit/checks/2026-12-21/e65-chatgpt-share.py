import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-chatgpt-share', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'ChatGPT holds over two-thirds of paying households and over half of net-new annual spend at twenty-three dollars per payer'}


def check(ctx):
    a = ctx.find('a16z', r'ChatGPT clearly stands apart, accounting for over two-thirds of paying households')
    b = ctx.find('a16z', r'Over the last 12 months, slightly more than half of new consumer spending has gone to ChatGPT')
    c = ctx.find('a16z2', r'ChatGPT: \$23\b')
    d = ctx.find('a16z2', r'Average monthly spend per paying household')
    return ctx.ok('a16z', a, 'Annual increment: ' + b + ' Monthly payer average (a16z2): ' + d + ' ' + c) if all((a,b,c,d)) else ctx.need('a16z', a, 'Need household share, annual incremental share, and monthly payer spend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
