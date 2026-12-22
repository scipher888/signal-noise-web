import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-capability-wins', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': 'capability always wins in the short run'}


def check(ctx):
    return ctx.need(None, None, 'Generalization about adoption, not an auditable measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
