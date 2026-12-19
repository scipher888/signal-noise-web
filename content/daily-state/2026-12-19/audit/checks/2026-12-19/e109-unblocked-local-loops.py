import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-unblocked-local-loops', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Muse Glimmer 1.5', 'quote': 'gives developers autonomous coding loops free from cloud throttles or policy blocks'}


def check(ctx):
    return ctx.need('meta', ctx.find('meta', r'Download the weights under Apache 2\.0'), 'Local deployment avoids a hosted dependency but does not establish the absence of all policy blocks in the model, harness, or tools.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
