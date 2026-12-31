import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-law-firm-docket', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Law firm docket page for a proposed class action')
    return ctx.ok('framing', q) if ctx.art_has(r'Hall Attorneys|law firm(?:.s)? docket') else ctx.fail('framing', q, 'Identify the law firm docket as the filing source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
