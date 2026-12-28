import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-punch-above-weight', 'artifact': 'episode', 'type': 'opinion', 'story': 'Riemann eight K and Qwen', 'quote': 'turning verified mathematical steps into clean training fuel that lets modest twenty-seven-billion-parameter models punch far above their weight'}


def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'average pass@4 more than doubles'), 'Measured gains do not settle the subjective comparison with model size.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
