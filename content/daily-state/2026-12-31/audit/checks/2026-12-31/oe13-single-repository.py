import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe13-single-repository', 'artifact': 'episode', 'type': 'objection', 'story': 'Ramp audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'on one critical infrastructure repository')
    r = r'\b(?:one|a single|a) (?:of Ramp.s )?critical (?:infrastructure )?(?:code )?repositor(?:y|ies)\b'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'State that the test used one critical repository.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
