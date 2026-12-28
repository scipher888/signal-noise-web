import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-native-queries', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'one hundred fifty-three native queries'}


def check(ctx):
    return ctx.require('claude2', r'the inner module executed 153 native system queries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
