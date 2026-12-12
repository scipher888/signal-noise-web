import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-clocktower-eleven', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR case studies', 'quote': 'all-model evil teams at mixed tables still lost all eleven Blood on the Clocktower games'}


def check(ctx):
    return ctx.require('metr', r'Evil teams that were only made up of models lost all 11 of their games', r'We set up each game as a single table with one human and the rest of the seats played by agents', note='Eleven games with all-model evil teams, not all 28 games in the evaluation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
