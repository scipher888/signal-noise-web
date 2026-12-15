import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-routine-interpretation', 'artifact': 'episode', 'type': 'comparison', 'story': 'Silent Earth', 'quote': 'looks less like adaptive purpose and more like a newly minted routine running on rails'}


def check(ctx):
    return ctx.need('silent', ctx.find('silent', r'It did not invent a new project or break out of its own watch routine'), 'Interpretation of motivation, not a measured comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
