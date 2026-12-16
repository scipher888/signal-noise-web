import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-test-prerequisites', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'GPT-6 Cyber NGINX test', 'quote': 'the test relied on an existing memory-reader primitive and local source code'}


def check(ctx):
    return ctx.require('dynamic', r'Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
