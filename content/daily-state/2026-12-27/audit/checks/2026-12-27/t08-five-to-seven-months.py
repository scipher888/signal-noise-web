import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-five-to-seven-months', 'artifact': 'takeaways', 'type': 'number', 'story': 'Open-model frontier gap', 'quote': 'five to seven months'}


def check(ctx):
    return ctx.require('open', r'agentic coding and STEM reasoning \(roughly five to seven months behind')


if __name__ == '__main__':
    run_cli(CLAIM, check)
