import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-blackberry-analogy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': 'Black Mamba Millionaire argued open-sourcing the stack turns closed labs into BlackBerry'}


def check(ctx):
    return ctx.require('blackmambamilli', r'@BlackMambaMilli: If \$NVDA goes full open source, OpenAI and Anthropic just became the next BlackBerry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
