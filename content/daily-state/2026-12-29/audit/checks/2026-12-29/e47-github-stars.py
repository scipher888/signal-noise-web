import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-github-stars', 'artifact': 'episode', 'type': 'number', 'story': 'Umber Finch', 'quote': 'passing three hundred stars'}


def check(ctx):
    q = ctx.find('anthropic2', r'\b[\d,]+ stars\b')
    if q:
        m = re.search(r'\b([\d,]+) stars\b', q, re.I)
        if m:
            return ctx.ok('anthropic2', q, 'More than 300 stars.') if int(m[1].replace(',', '')) > 300 else ctx.fail('anthropic2', q, 'The snapshot does not exceed 300 stars.')
    return ctx.need('anthropic2', q, 'Need a numeric star count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
