import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-software-gains', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Efficiency gains', 'quote': 'software efficiency gains are real'}


def check(ctx):
    return ctx.require('openai', r'average electricity per query fell 27% and average water at the data center fell 49%', r'Most of that came from improvements to our software', note='Supported as a company-reported improvement, not independent confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
