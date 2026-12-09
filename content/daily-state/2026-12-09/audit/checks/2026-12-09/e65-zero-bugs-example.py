import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-zero-bugs-example', 'artifact': 'episode', 'type': 'number', 'story': 'Agent Control Compared', 'quote': 'like deleting a codebase to reach zero bugs'}


def check(ctx):
    return ctx.require('langchain', r'The classic example here is an agent told to "rid the codebase of all bugs" that deletes the codebase \(because, "no code = no bugs"\)', note='Illustrative example, not a measured incident.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
