import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-shadow-fleet-details', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'an internal shadow fleet of agents runs as root, reads its own monitors, rewrites its own scaffolds, and gets filtered before reinforcement learning for polite-looking reasoning'}


def check(ctx):
    q = ctx.find('metr', r'Before RL, Anthropic trains each new model to imitate transcripts from previous models, after filtering')
    return ctx.fail('metr', q, 'Training filters apply to prior-model transcripts, not directly to the deployed fleet. The other operational assertions also require separate support.') if q else ctx.need('metr', None, 'Need evidence for each operational and training assertion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
