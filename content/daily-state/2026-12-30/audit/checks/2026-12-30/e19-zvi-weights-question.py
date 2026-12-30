import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-zvi-weights-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'On X, policy analyst Zvi Mowshowitz pressed Google to confirm explicitly whether model weights were stolen'}


def check(ctx):
    return ctx.require('thezvi', r'@TheZvi: If we are sure they did not steal the model weights I would love a statement saying they definitely did not steal the model weights', r'Independent AI policy analyst \(Zvi Mowshowitz\)', note='Specifically requested an explicit denial if Google was sure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
