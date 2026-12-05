import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-algorithmic-gains', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic disclosures', 'quote': 'because algorithmic gains now outpace raw compute'}


def check(ctx):
    return ctx.require('anthropic', r'algorithmic progress has been swift, and has dominated the growth in model capabilities over the last few years')


if __name__ == '__main__':
    run_cli(CLAIM, check)
