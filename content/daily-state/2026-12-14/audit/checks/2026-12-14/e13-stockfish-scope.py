import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-stockfish-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'plus a slow Stockfish chess match'}


def check(ctx):
    q = ctx.find('nethack', r'In a separate experiment.*Stockfish chess engine')
    return ctx.fail('nethack', q, 'Stockfish was a separate experiment, not an additional planted game.') if q else ctx.need('nethack', None, 'Verify the scope of the chess test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
