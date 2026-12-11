import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-automated-research-rating', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Model Seven', 'quote': 'Anthropic raised automated AI research risk from low to uncertain'}


def check(ctx):
    return ctx.require('anthropic', r'catastrophic risk from automating AI R&D.*?to be “low”', r'We now assess the risk to be “uncertain”')


if __name__ == '__main__':
    run_cli(CLAIM, check)
