import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-metr-embedded-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'METR control report', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent embedded third-party evaluation at Anthropic')
    if not q:
        return ctx.need('framing', None, 'Find report provenance.')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:independent|third[- ]party).{0,70}(?:embedded|on[- ]site)|(?:embedded|on[- ]site).{0,70}(?:independent|third[- ]party)') else ctx.fail('framing', q, 'Identify METR’s work as an independent embedded assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
