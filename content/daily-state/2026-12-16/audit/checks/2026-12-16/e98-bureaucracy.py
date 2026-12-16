import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-bureaucracy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent scaling', 'quote': 'looks more like noisy bureaucracy than effortless takeoff'}


def check(ctx):
    return ctx.need(None, None, 'Editorial analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
