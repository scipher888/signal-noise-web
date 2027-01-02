import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-creator-ban-count', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': 'after saying OpenAI banned him over a dozen times'}


def check(ctx):
    return ctx.require('blueemi99', r'After getting banned twice earlier.*he says OpenAI banned him .*at least a dozen more times')


if __name__ == '__main__':
    run_cli(CLAIM, check)
