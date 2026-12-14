import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-covert-strength', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'strong covert capabilities'}


def check(ctx):
    return ctx.require('thezvi', r'Model 7 has substantially stronger covert capabilities')


if __name__ == '__main__':
    run_cli(CLAIM, check)
