import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't22-danger-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic pretraining policy', 'quote': 'dangerous compute multipliers'}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic argued that enough compute multipliers would allow dangerous models', note='Anthropic’s claimed risk concerns proliferation and resulting capabilities, not an intrinsic hazard for every efficiency improvement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
