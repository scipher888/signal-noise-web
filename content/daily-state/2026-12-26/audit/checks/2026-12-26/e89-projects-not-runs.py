import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-projects-not-runs', 'artifact': 'episode', 'type': 'number', 'story': 'Multi-agent drift', 'quote': 'twenty-three simulations'}


def check(ctx):
    return ctx.support_or_contradict('multi2', r'\b23 simulations\b', r'All 23 Building Worlds projects alongside 46 external studies', 'The 23 figure is labeled projects, not simulation runs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
