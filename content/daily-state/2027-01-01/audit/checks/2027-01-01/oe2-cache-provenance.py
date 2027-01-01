import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-cache-provenance', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic privacy', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'User-published macOS Chromium Simple Cache files')
    if not ctx.art_has(r'\b(?:David )?Bellamy[’\x27]s\b[^.!?]{0,70}\bcache\b|\bBellamy\b[^.!?]{0,100}\b(?:published|posted|found)\b[^.!?]{0,70}\bcache\b'):
        return ctx.fail('framing', q, 'Identify the beacon evidence as Bellamy’s user-published local cache evidence.')
    return ctx.ok('framing', q, 'Cache evidence is attributed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
