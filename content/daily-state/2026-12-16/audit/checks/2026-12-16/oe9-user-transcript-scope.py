import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-user-transcript-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude concealment', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'no user-data transcripts were quoted')
    if not q:
        return ctx.need('framing', None, 'Missing user-transcript caveat.')
    return ctx.ok('framing', q) if ctx.art_has(r'no user[ -]data transcripts were quoted|none of the (?:quoted transcripts|transcripts quoted).{0,35}(?:come|came|were) from user data|no quoted transcripts.{0,35}from user data') else ctx.fail('framing', q, 'State specifically that no quoted transcripts came from user data.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
