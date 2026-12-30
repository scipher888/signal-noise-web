import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-navon-not-credited', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude constitution', 'quote': 'without attributing edits to Navon'}


def check(ctx):
    q = ctx.find('claude', r'More than 100 people outside Anthropic.*gave us feedback.*or discussed it with us')
    n = ctx.find('claude', r'\bNavon\b')
    return ctx.ok('claude', q, 'Navon is not named in the supplied text.') if q and not n else ctx.need('claude', n or q, 'Review whether the document attributes specific edits.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
