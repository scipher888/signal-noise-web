import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-foldseek-not-banned', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Foldseek patent filings', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'paused by automated filters rather than banned')
    return ctx.ok('framing', q) if ctx.art_has(r'\b(?:automated|automatic) (?:safety |biology )?filters?\b') and ctx.art_has(r'\b(?:not banned|rather than (?:an account ban|banned)|no (?:sign|evidence)(?:[^.!?]{0,80})\bbanned\b|no account ban)\b') else ctx.fail('framing', q, 'Explicitly distinguish automated prompt pauses from an account ban.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
