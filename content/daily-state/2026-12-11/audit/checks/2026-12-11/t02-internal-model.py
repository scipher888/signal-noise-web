import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-internal-model', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic Model Seven', 'quote': 'its unreleased Model Seven'}


def check(ctx):
    return ctx.require('anthropic', r'internal deployment of Model 7', r'our newest internal models', note='The primary update identifies Model 7 as an internally deployed model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
