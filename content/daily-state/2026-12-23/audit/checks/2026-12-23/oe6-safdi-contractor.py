import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-safdi-contractor', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude science backlash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'contractor in Jan 2027')
    return ctx.ok('framing', q) if ctx.art_has(r'contracting for Anthropic in January|Anthropic (?:as a )?contractor.{0,35}Jan(?:uary)?') else ctx.fail('framing', q, 'Disclose Safdi’s upcoming contractor relationship.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
