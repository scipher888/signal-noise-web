import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-nearly-one-seven', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Reaction on X', 'quote': 'nearly one point seven million'}


def check(ctx):
    q = ctx.find('binji_x', r'\d+(?:\.\d+)? million people had already seen the word cracked')
    if not q:
        return ctx.need('binji_x', None, 'No audience figure found.')
    n = float(re.search(r'(\d+(?:\.\d+)?) million people', q, re.I).group(1))
    return ctx.ok('binji_x', q) if 1.65 <= n < 1.7 else ctx.fail('binji_x', q, 'Not below and within rounding distance of 1.7 million.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
