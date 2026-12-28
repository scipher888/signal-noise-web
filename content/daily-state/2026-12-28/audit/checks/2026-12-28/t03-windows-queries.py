import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-windows-queries', 'artifact': 'takeaways', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'could run 153 Windows queries'}


def check(ctx):
    return ctx.require('claude2', r'capable of running 153 native Windows system queries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
