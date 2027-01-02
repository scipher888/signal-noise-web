import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-zero-sessions', 'artifact': 'episode', 'type': 'number', 'story': 'Closed AI harnesses', 'quote': 'European data exports returned zero Codex Desktop sessions'}


def check(ctx):
    return ctx.require('closed2', r'In our November check of official EU data exports,.*local Codex Desktop sessions weren.t there at all \(0 sessions returned', note='The count applies to the authors’ November check.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
