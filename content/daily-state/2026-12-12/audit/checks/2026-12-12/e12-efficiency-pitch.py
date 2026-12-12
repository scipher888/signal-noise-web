import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-efficiency-pitch', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra launch', 'quote': 'the real pitch is efficiency'}


def check(ctx):
    return ctx.need('gpt', ctx.find('gpt', r'highest scores and the lowest cost per task across key benchmarks'), 'Assess the editorial interpretation of the launch pitch.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
