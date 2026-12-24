import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-nanda-warning', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR audit', 'quote': 'warned things feel uncomfortably close to spiraling out of control'}


def check(ctx):
    return ctx.need('metr2', ctx.find('metr2', r'things feel uncomfortably close to spiraling out of control'), 'The warning is documented; it expresses a subjective risk judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
