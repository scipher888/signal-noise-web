import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-four-stories', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Across all four stories'}


def check(ctx):
    p = r'\bSTORY:'
    q = ctx.find('framing', r'\bSTORY:[\s\S]*\bSTORY:[\s\S]*\bSTORY:[\s\S]*\bSTORY:')
    if not q:
        return ctx.need('framing', ctx.find('framing', p), 'A sentence-level match cannot count separate scan entries.')
    if ctx.find('framing', r'\bSTORY:(?:[\s\S]*\bSTORY:){4}'):
        return ctx.fail('framing', q, 'The scan contains at least five story headers.')
    return ctx.ok('framing', q, 'Four scan story headers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
