import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-gao-security-dilemma', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'Gao warned containment triggers a Cold War security dilemma accelerating rival self-reliance'}


def check(ctx):
    return ctx.require('snowden2', r'Any attempt by either side to contain the other will only strengthen the latter.s resolve to become technologically self-reliant', r'It reminds me of the classic security dilemma that fueled the Cold War nuclear arms race', note='Verifies Gao’s warning and analogy, not the prediction as fact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
