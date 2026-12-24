import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-raindrop-resolution', 'artifact': 'episode', 'type': 'number', 'story': 'GPT-Ada showcase', 'quote': 'zero point one four millimeter raindrop surface tension'}


def check(ctx):
    q = ctx.find('openai', r'raindrop breaks free.*surface tension at a resolution of 0\.14 millimeters')
    return ctx.fail('openai', q, '0.14 mm is simulation resolution, not a value of surface tension.') if q else ctx.need('openai', None, 'No matching raindrop measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
