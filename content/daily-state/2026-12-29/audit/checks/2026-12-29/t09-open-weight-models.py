import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-open-weight-models', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Foldseek patent filings', 'quote': 'open-weight models'}


def check(ctx):
    return ctx.require('steinegger', r'He now plans to move his lab to open-weight models running on its own servers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
