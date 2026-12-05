import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-forecast-versus-gate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Loss as a safety gate', 'quote': 'Kaplan argues that pretraining loss works well for forecasting, yet fails as a safety gate'}


def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer', r'Loss is an excellent research tool.*forecast the strength of a model after its pretraining', r'loss would be a poor gate on other risks, such as misalignment', note='Supported as a criticism of loss alone, not of using loss alongside other measures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
