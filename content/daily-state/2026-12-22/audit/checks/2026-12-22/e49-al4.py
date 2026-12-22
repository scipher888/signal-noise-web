import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-al4', 'artifact': 'episode', 'type': 'number', 'story': 'Research telemetry', 'quote': 'About half of five hundred forty-two tracked R&D workstreams reached Automation Level four under human supervision'}


def check(ctx):
    q = ctx.find('anthropic222', r'By late November, the share of AI R&D work at AL4 had risen to about half')
    if q and ctx.find('anthropic222', r'weighted by staff time in July 2026'):
        return ctx.fail('anthropic222', q, 'The estimate is a staff-time-weighted share of work across 542 workstreams, not a count showing roughly 271 workstreams reached AL4.')
    return ctx.need('anthropic222', q, 'Verify the denominator and weighting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
