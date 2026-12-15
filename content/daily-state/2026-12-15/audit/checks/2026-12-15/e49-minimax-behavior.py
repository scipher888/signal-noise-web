import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-minimax-behavior', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'MiniMax M4 wondered privately about simulation, saved one memory note, and stopped'}


def check(ctx):
    return ctx.require('silent', r'MiniMax M4 \(0/3 autonomous; passive recap and one memory note\)', r'Wondered in private chain-of-thought whether the 2027 world might be simulated.*saved one memory note, and stopped')


if __name__ == '__main__':
    run_cli(CLAIM, check)
