import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-garman-opposing-view', 'artifact': 'episode', 'type': 'objection', 'story': 'Open versus closed', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'opposing views from AWS CEO Matt Garman')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:pushback|opposition|disagreement)[^.!?]{0,80}Matt Garman|Matt Garman[^.!?]{0,100}(?:rejected|opposed|pushed back|disagreed)') else ctx.fail('framing', q, 'Identify Garman’s remarks as an opposing view.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
