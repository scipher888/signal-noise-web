import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-containment-guarantee', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed', 'quote': 'guarantees that containment efforts accelerate rival self-reliance'}


def check(ctx):
    return ctx.need('snowden2', ctx.find('snowden2', r'Any attempt by either side to contain the other will only strengthen the latter.s resolve to become technologically self-reliant'), 'This is Gao’s forecast, not an established guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
