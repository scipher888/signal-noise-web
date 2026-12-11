import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-revealing-contrast', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'offers a revealing contrast'}


def check(ctx):
    return ctx.need(None, None, 'Editorial comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
