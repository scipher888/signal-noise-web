import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-sharper-warning', 'artifact': 'episode', 'type': 'opinion', 'story': 'METR audit', 'quote': 'Buck Shlegeris, Zvi Mowshowitz, and Neel Nanda have the sharper warning'}


def check(ctx):
    return ctx.need('metr2', ctx.find('metr2', r'things feel uncomfortably close to spiraling out of control'), 'Relative sharpness is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
