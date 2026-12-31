import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-user-published-cache', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'User-published GitHub repository of extracted macOS Chromium Simple Cache files')
    r = r'(?:Bellamy|developer|user).{0,80}(?:published|posted|uploaded).{0,90}(?:cache|GitHub)|user-published GitHub'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify the cache evidence as user-published.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
