import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-drift-research', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Multi-agent drift', 'quote': 'new research into multi-agent bureaucracy and evil attractor states'}


def check(ctx):
    return ctx.require('framing', r'Multi-Agent Bureaucracy and Evil Attractor States Probe Autonomous Model Drift', r'Author-reported experimental multi-agent simulations', r'Independent researcher empirical study')


if __name__ == '__main__':
    run_cli(CLAIM, check)
