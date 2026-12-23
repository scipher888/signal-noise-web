import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-metr-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'METR released an embedded alignment assessment of Anthropic models'}


def check(ctx):
    return ctx.require('metr', r'Independent Assessment of Plausible Worst-Case Misalignment in Anthropic Models', r'a team of researchers from METR was embedded at Anthropic to investigate misalignment in Anthropic models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
