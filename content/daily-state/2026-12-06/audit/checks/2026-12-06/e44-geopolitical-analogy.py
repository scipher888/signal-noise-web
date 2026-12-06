import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-geopolitical-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI geopolitics', 'quote': 'The same trap appears in geopolitics.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial analogy between distinct domains.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
