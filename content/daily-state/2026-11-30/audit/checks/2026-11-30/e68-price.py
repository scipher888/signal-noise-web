import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-price', 'artifact': 'episode', 'type': 'number', 'story': 'Qwen Audio', 'quote': 'roughly four cents per minute'}


def check(ctx):
    s = ctx.find('qwen', r'\$[\d.]+\s*Per second')
    if not s: return ctx.need('qwen', None, 'No per-second rate.')
    cents = float(re.search(r'\$([\d.]+)\s*Per second', s, re.I)[1]) * 6000
    return ctx.ok('qwen', s, 'Rounded to the nearest cent per minute.') if round(cents) == 4 else ctx.fail('qwen', s, 'Converted rate does not round to four cents per minute.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
