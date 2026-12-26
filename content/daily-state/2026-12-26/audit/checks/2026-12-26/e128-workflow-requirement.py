import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-workflow-requirement', 'artifact': 'episode', 'type': 'opinion', 'story': 'Multi-agent drift', 'quote': 'Even polite agents warp shared records unless workflows enforce strict state ownership and deterministic checks'}


def check(ctx):
    return ctx.need('multi2', ctx.find('multi2', r'A shared memo or earlier decisive evidence prevented the drift in earlier scenarios'), 'The universal necessity claim is an editorial inference, not established by these simulations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
