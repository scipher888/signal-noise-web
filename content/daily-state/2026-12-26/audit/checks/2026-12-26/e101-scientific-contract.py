import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-scientific-contract', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': 'silent data alteration breaks the bedrock contract of scientific computing'}


def check(ctx):
    return ctx.need(None, None, 'Normative claim about scientific computing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
