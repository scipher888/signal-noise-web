import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-demo-inputs', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': "OpenAI's own report notes the demo depended on an existing reader primitive and source access"}


def check(ctx):
    return ctx.require('dynamic', r'Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
