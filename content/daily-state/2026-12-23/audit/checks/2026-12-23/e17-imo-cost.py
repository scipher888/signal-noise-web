import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-imo-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Mistral Discovery', 'quote': 'for under one dollar versus fifty-one dollars for Claude'}


def check(ctx):
    return ctx.require('mistral', r'42/42, for less than \$1 for Flash versus \$51 for Claude')


if __name__ == '__main__':
    run_cli(CLAIM, check)
