import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-local-adoption-causation', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed AI', 'quote': 'heavy closed-API friction drives developers straight to local weights'}


def check(ctx):
    return ctx.need('open', ctx.find('open', r'Motivated users can now run agents'), 'Local capability does not establish the claimed adoption behavior or cause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
