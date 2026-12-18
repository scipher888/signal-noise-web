import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-commercial-conflicts', 'artifact': 'episode', 'type': 'attribution', 'story': 'Benchmark audit', 'quote': 'warned of commercial conflicts when vendors sell ten-thousand-dollar training tasks while running leaderboards'}


def check(ctx):
    return ctx.require('gpt63', r'Individual tasks sell for as much as \$10,000 apiece', r'Commercial conflicts happen when benchmark creators also sell training data or RL environments to the labs they rank', r'Mercor CEO Brendan Foody said tasks run from \$50 to \$10,000')


if __name__ == '__main__':
    run_cli(CLAIM, check)
