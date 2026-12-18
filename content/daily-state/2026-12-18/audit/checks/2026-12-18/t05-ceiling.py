import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-ceiling', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic conjecture catalog', 'quote': 'up to one hundred million dollars'}


def check(ctx):
    return ctx.require('claude', r'providing up to \$100 million in funding for scientists to pursue these conjectures')


if __name__ == '__main__':
    run_cli(CLAIM, check)
