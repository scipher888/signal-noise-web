import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-routine-gaps', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind intrusion', 'quote': "Naam's depreciation point holds for routine capability gaps"}


def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'decline in value every day, as open weight models improve'), 'The source does not distinguish routine capability gaps from other capabilities.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
