import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-vendor-repository', 'artifact': 'episode', 'type': 'objection', 'story': 'Requesty benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'vendor benchmark on Requesty.s own Go backend repository')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:vendor|internal)[^.!?]{0,100}own Go (?:backend|repository|codebase)') else ctx.fail('framing', q, 'Identify the vendor’s own Go repository and internal test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
