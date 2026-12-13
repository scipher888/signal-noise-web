import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-researcher-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'Even when Lean compiles, researchers note a model could misstate a conjecture or exploit verifier bugs'}


def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'the Lean proof answers the wrong question'), 'The thread discusses the risks, but does not establish the attribution to researchers for both observations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
