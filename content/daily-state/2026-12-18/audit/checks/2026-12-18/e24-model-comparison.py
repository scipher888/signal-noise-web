import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-model-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude Conjectures', 'quote': 'one internal Model 7 agent beat one hundred Opus 5.5 agents on twenty-four-hour discovery runs'}


def check(ctx):
    return ctx.require('kimmonismus', r'A single Model 7 agent \(Anthropics internal model\) outperforms 100 Opus 5\.5 agents', r'gave each team 24 hours to autonomously search biological datasets', note='Supports the attributed X claim only; not an independent measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
