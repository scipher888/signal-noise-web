import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-view-count', 'artifact': 'episode', 'type': 'number', 'story': 'Reaction on X', 'quote': 'drew nearly one point seven million views'}


def check(ctx):
    q = ctx.find('binji_x', r'\d+(?:\.\d+)? million people had already seen the word cracked')
    if not q:
        return ctx.need('binji_x', None, 'No matching audience figure.')
    n = float(re.search(r'(\d+(?:\.\d+)?) million people', q, re.I).group(1))
    if not 1.65 <= n < 1.7:
        return ctx.fail('binji_x', q, 'The cited audience does not round up to 1.7 million.')
    return ctx.need('binji_x', q, 'The number is consistent, but people who saw the word are not explicitly a platform view count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
