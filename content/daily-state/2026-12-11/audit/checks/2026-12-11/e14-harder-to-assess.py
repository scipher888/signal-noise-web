import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-harder-to-assess', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic risk update', 'quote': 'its unreleased Model Seven is harder to assess'}


def check(ctx):
    return ctx.require('anthropic', r'internal deployment of Model 7', r'Model 7.*?inherently harder than before to be confident in our assessments')


if __name__ == '__main__':
    run_cli(CLAIM, check)
