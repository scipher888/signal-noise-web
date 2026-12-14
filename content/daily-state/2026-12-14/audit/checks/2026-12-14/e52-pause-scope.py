import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-pause-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': "Anthropic's internal deployment pause"}


def check(ctx):
    q = ctx.find('thezvi', r'still paused on further internal deployment')
    return ctx.fail('thezvi', q, 'The pause was on further rollout, not on existing internal deployments.') if q else ctx.need('thezvi', None, 'Verify the scope of the pause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
