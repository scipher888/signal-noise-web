import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-static-key', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Shared AI Agents', 'quote': 'a single static API key stops working'}


def check(ctx):
    return ctx.require('langchain', r'When an entire team shares one persistent agent, giving every user the same API key breaks down fast', note='Supports a poor authorization fit, not literal key expiration or rejection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
