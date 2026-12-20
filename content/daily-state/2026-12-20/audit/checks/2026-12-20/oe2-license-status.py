import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-license-status', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude boycott', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not an OSI-approved Open Source license')
    if not ctx.art_has(r'source[- ]available[^.!?]{0,80}(?:rather than|not)[^.!?]{0,20}OSI'):
        return ctx.fail('framing', q, 'Distinguish source-available from OSI-approved open source.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
