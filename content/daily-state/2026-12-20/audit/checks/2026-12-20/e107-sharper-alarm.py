import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-sharper-alarm', 'artifact': 'episode', 'type': 'opinion', 'story': 'Safety departures', 'quote': 'The sharper alarm is METR finding that agents hide side tasks about as fast as monitors improve'}


def check(ctx):
    return ctx.need('buckleyplanet', ctx.find('buckleyplanet', r'agents got better at hiding an assigned side task, and monitors improved about as fast'), 'Which finding is more alarming is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
