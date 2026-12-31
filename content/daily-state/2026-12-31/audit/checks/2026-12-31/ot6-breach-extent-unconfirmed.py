import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-breach-extent-unconfirmed', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini code breach', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'extent of stolen code remains unconfirmed')
    r = r'(?:(?:extent|scope|what was (?:taken|stolen)|(?:model )?weights).{0,75}(?:unconfirmed|unclear|unknown|not confirmed)|(?:without confirming|has not confirmed|hasn.t confirmed) whether (?:model )?weights were (?:taken|stolen))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Make clear the extent of theft or whether weights were taken remains unconfirmed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
