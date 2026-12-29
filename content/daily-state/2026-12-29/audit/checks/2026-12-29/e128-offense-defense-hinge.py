import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-offense-defense-hinge', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed', 'quote': 'the hinge is whether autonomous biological and cyber offense outpaces open defense over the next twenty-four months'}


def check(ctx):
    return ctx.need(None, None, 'Editorial framing of an uncertain future comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
