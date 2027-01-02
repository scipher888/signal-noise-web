import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-verification-hinge', 'artifact': 'episode', 'type': 'opinion', 'story': 'Willison review commentary', 'quote': 'the hinge is whether verification systems can scale as fast as agent loops'}


def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'This verification question has turned out to be one of the most interesting and challenging questions of the year'), 'The stated deciding factor is editorial analysis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
