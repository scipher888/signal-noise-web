import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-congress-convenes', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed', 'quote': 'before Congress convenes in January'}


def check(ctx):
    q = ctx.find('snowden', r'Democrats take control of it in January')
    return ctx.need('snowden', q, 'A January change of control does not establish the convening date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
