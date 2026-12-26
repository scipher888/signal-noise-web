import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-jeremy-urgency', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': 'colleague Jeremy agreed the gap needs urgent fixing'}


def check(ctx):
    return ctx.require('metr', r'jeremy \(Anthropic\): I agree that this is a concerning gap we need to fix with urgency')


if __name__ == '__main__':
    run_cli(CLAIM, check)
