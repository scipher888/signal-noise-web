import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-internal-test', 'artifact': 'takeaways', 'type': 'objection', 'story': 'GPT-6 Cyber NGINX test', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported security research on an internal Rocky Linux test server')
    if not q:
        return ctx.need('framing', None, 'Missing test framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'OpenAI (?:reports|reported|says)|company-reported') and ctx.art_has(r'Rocky Linux.{0,35}(?:test server|test machine)|(?:internal|test).{0,35}Rocky Linux') else ctx.fail('framing', q, 'Identify company reporting and the internal Rocky Linux test environment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
