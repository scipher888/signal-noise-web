import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-december-acknowledgments', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'Its December constitution references over one hundred unnamed external contributors without attributing edits to Navon'}


def check(ctx):
    q = ctx.find('claude', r'More than 100 people outside Anthropic.*gave us feedback.*or discussed it with us')
    n = ctx.find('claude', r'\b(?:Mois|Navon)\b')
    if n:
        return ctx.need('claude', n, 'Review whether this mention attributes edits.')
    return ctx.ok('claude', q, 'The collective acknowledgment names no one in this group, and the snapshot does not name Navon.') if q else ctx.need('claude', None, 'Verify the collective acknowledgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
