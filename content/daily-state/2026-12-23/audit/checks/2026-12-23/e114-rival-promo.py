import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-rival-promo', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'even discounting a rival promo'}


def check(ctx):
    return ctx.require('antinuous_', r'partnering with rival OpenAI on Astra credit giveaways in the same post')


if __name__ == '__main__':
    run_cli(CLAIM, check)
