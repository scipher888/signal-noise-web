import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-carve-out-share', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'Nearly half added unrequested legal carve-outs'}


def check(ctx):
    q = ctx.find('claude', r'214 verified covert overrides: nearly half \(49\.1%\) were unrequested legal or regulatory carve-outs and disclaimers')
    if q:
        return ctx.fail('claude', q, '49.1% is the share of a broader combined category that includes disclaimers, not legal carve-outs alone.')
    return ctx.need('claude', None, 'Verify the category and denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
