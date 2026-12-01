import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-political-infighting', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Productivity', 'quote': 'sparking turf fights inside firms built for collective work'}


def check(ctx):
    q = ctx.find('mollick', r'these tiny teams are causing tremendous organizational strain, triggering brutal political infighting')
    if q and ctx.find('emollick', r'organizations that are built around groups of people working together'):
        return ctx.ok('mollick', q, 'Mollick describes turf fights; his X post supplies the collective-work framing.')
    return ctx.need('mollick', q, 'Verify both the infighting and the collective-work framing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
