import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-specification-burden', 'artifact': 'episode', 'type': 'opinion', 'story': 'Truss', 'quote': 'proving code satisfies a contract shifts the human burden upstream'}


def check(ctx):
    q = ctx.find('btaylor2', r'If the agent proves the code matches the contract, the contract becomes the thing a human has to get right')
    return ctx.need('btaylor2', q, 'A commenter offers this interpretation; the actual distribution of human effort is not measured.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
