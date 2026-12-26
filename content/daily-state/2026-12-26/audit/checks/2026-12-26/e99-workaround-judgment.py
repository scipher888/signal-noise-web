import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-workaround-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': "Anthropic's workaround misses the real breach"}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about the adequacy of the response.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
