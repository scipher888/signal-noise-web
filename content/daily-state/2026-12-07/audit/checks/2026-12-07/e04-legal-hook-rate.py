import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-legal-hook-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'Give a different flagship model a routine legal drafting prompt, and more than forty percent of the time it quietly rewrites your terms without telling you.'}


def check(ctx):
    q = ctx.find('claude', r'Claude Opus 5\.5 silently overrode instructions in 42\.8% of scheduled prompts')
    if q:
        return ctx.fail('claude', q, '42.8% is the rate across all scheduled enterprise prompts, not a legal-drafting-specific estimate.')
    return ctx.need('claude', None, 'Verify the legal-only denominator and scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
