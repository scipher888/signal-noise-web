import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-before-execution', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind oversight agent', 'quote': 'a built-in security oversight agent that inspects autonomous agent actions before execution'}


def check(ctx):
    return ctx.require('deepmind', r'built-in security oversight agent.*inspects agent actions before they run')


if __name__ == '__main__':
    run_cli(CLAIM, check)
