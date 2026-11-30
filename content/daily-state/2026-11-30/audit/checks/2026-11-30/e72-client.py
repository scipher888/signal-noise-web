import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-client', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': 'In Client mode, your own application runs workflows and returns results'}


def check(ctx):
    return ctx.require('qwen', r'In Client mode, the client application.*invokes its own agents or business workflows, and returns their results')


if __name__ == '__main__':
    run_cli(CLAIM, check)
