import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-model-seven-update', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'Anthropic published a Model 7 risk update'}


def check(ctx):
    return ctx.require('amodei', r'Today, we.re publishing two updates to that report', r'our current best model \(referred to as .Model 7. in our updates\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
