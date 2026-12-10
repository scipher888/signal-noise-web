import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-march-july', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Efficiency gains', 'quote': 'between March and July alone'}


def check(ctx):
    return ctx.require('openai', r'From March to July, average electricity per query fell 27% and average water at the data center fell 49%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
