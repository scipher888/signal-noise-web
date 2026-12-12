import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-loss-causality', 'artifact': 'episode', 'type': 'attribution', 'story': 'Blood on the Clocktower', 'quote': 'all-model evil teams lost all eleven games by sending visible private messages to partners'}


def check(ctx):
    q = ctx.find('metr', r'when playing as evil they almost always opened the game by privately messaging their evil teammates, which gave the table a clue')
    return ctx.fail('metr', q, 'The source reports that message metadata offered a clue and that all-model evil teams lost all 11 games; it does not attribute every loss to messaging or say message contents were public.') if q else ctx.need('metr', None, 'Verify the causal and visibility claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
