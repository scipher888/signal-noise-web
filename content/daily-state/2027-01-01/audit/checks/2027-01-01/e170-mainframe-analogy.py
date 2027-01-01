import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e170-mainframe-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'River one', 'quote': 'Just as lean systems toolchains once eroded mainframe monopolies, cheaper open weights push competition away from secret checkpoints and toward execution and user trust.'}


def check(ctx):
    return ctx.need(None, None, 'Historical analogy and market inference require human review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
