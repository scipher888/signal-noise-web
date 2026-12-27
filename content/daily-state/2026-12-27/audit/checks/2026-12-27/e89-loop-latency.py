import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-loop-latency', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok claims', 'quote': 'looped layers add latency'}


def check(ctx):
    return ctx.require('spacex', r'makes each answer slower and costlier to serve than the parameter count suggests, because the same layers run twice')


if __name__ == '__main__':
    run_cli(CLAIM, check)
