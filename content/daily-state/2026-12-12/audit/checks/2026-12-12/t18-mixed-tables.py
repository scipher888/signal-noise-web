import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-mixed-tables', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR case studies', 'quote': 'all-model evil teams at mixed tables'}


def check(ctx):
    return ctx.require('metr', r'Evil teams that were only made up of models lost all 11 of their games', r'We set up each game as a single table with one human and the rest of the seats played by agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
