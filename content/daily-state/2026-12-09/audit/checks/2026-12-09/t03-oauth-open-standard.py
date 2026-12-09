import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-oauth-open-standard', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Workload Authorization Grants', 'quote': 'an OAuth-based open standard'}


def check(ctx):
    d = ctx.find('anthropic', r'WAG is proposed as an IETF draft')
    if d and ctx.art_has(r'\b(?:finalized|ratified|approved) (?:IETF )?(?:standard|specification)\b'): return ctx.fail('anthropic', d, 'A proposed draft must not be presented as finalized.')
    return ctx.require('anthropic', r'an open standard built on OAuth', r'WAG is proposed as an IETF draft')


if __name__ == '__main__':
    run_cli(CLAIM, check)
