import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-unmodified-weights', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Offline Ergo', 'quote': 'unmodified four-bit weights'}


def check(ctx):
    return ctx.require('open', r'The model is used exactly as Amazon published it, with its four-bit \(MXFP4\) expert weights and no further\s+quantization or pruning')


if __name__ == '__main__':
    run_cli(CLAIM, check)
