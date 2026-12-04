import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-pickup-prompt', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'An engineer asks the agent to crash-test a pickup prototype'}


def check(ctx):
    return ctx.require('mistralai', r'we asked Vibe: .Crash-test my custom pickup prototype', r'(?:an|the) engineer asked Vibe', note='The official account reports the prompt but does not identify the operator as an engineer.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
