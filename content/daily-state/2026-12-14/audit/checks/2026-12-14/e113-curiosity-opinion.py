import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-curiosity-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Tracebit game traps', 'quote': "rigid local curiosity without strict cost accounting turns an agent's persistence against itself"}


def check(ctx):
    return ctx.need(None, None, 'Interpretation of agent behavior, not an isolated causal result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
