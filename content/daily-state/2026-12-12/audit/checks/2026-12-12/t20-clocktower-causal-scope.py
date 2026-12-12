import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-clocktower-causal-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR case studies', 'quote': 'all-model evil teams at mixed tables still lost all eleven Blood on the Clocktower games to basic operational mistakes'}


def check(ctx):
    q = ctx.find('metr', r'when playing as evil they almost always opened the game by privately messaging their evil teammates, which gave the table a clue')
    return ctx.fail('metr', q, 'The note reports mistakes and 11 losses but does not establish that mistakes caused all 11 losses.') if q else ctx.need('metr', None, 'Verify causal attribution for the losses.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
