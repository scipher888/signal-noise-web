import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-bright-line', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Desktop device check', 'quote': 'shipping an undisclosed, encrypted payload inside a desktop productivity app that a remote server can unlock to inspect loaded tools, network ports, and input activity crosses a bright line'}


def check(ctx):
    return ctx.need('claude2', ctx.find('claude2', r'Critics argued that shipping an opaque, remotely decrypted binary'), 'Where to draw the trust boundary is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
