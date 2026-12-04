import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-failing-mount-loads', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'the network tracks how a single failing mount shifts loads across the frame'}


def check(ctx):
    q = ctx.find('mistral', r'If an engine mount fails.*changing how the cabin deforms')
    return ctx.fail('mistral', q, 'A motivating example of connector behavior is not a demonstrated network prediction of mount-specific load redistribution.') if q else ctx.need('mistral', None, 'Verify the specific network capability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
