import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-lambert', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'Nathan Lambert urged critics to stop attacking Andrej Karpathy'}


def check(ctx):
    return ctx.require('natolambert', r'@natolambert:.*criticizing karpathy.*need to show some respect and let the guy live his life')


if __name__ == '__main__':
    run_cli(CLAIM, check)
