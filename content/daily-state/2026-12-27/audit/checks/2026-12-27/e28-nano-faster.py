import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-nano-faster', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': 'faster than Mistral five Flash'}


def check(ctx):
    return ctx.require('nvidia2', r'Nano passed all 20 JavaScript tests and all 18 Swift tests, finishing faster on the clock than the much larger Mistral 5 Flash')


if __name__ == '__main__':
    run_cli(CLAIM, check)
