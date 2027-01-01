import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-patel-rebuttal', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': "Dylan Patel rebutted distillation rumors from Grok five's distinct error patterns"}


def check(ctx):
    return ctx.require('spacexsi2', r'rumors alleging Grok 5 was distilled from Anthropic models, SemiAnalysis.s Dylan Patel pushed back directly:.*different error patterns')


if __name__ == '__main__':
    run_cli(CLAIM, check)
