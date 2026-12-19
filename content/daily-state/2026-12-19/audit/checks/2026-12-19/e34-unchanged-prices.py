import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-unchanged-prices', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': 'Priced unchanged at one dollar fifty cents input and seven dollars fifty cents output per million tokens'}


def check(ctx):
    return ctx.require('gemini2', r'keep the same API rate as Hydrogen: \$1\.50 per million input tokens and \$7\.50 per million output tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
