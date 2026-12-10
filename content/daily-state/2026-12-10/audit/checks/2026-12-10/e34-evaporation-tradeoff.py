import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-evaporation-tradeoff', 'artifact': 'episode', 'type': 'comparison', 'story': 'Cooling tradeoff', 'quote': 'evaporative cooling consumes more water in order to use less electricity'}


def check(ctx):
    q = ctx.find('openai', r'cool through evaporation, which consumes water but can use less electricity')
    if q:
        return ctx.fail('openai', q, 'The source says evaporation can use less electricity, not that the saving is assured or the purpose in every case.')
    return ctx.need('openai', None, 'Cooling tradeoff wording not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
