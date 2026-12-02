import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-deepmind-benchmark-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'CellGemma', 'quote': 'DeepMind reports it beat the baseline average across all thirty-two benchmark splits on ten datasets'}


def check(ctx):
    return ctx.require('framing', r'benchmark results across 32 evaluations are developer-reported', note='This verifies attribution only. The comparison and dataset count are checked separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
