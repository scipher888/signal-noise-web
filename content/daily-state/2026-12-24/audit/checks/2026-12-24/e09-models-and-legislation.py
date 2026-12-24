import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-models-and-legislation', 'artifact': 'episode', 'type': 'comparison', 'story': 'Federal AI agency', 'quote': 'models now beat humans in important areas and outpace fixed legislation'}


def check(ctx):
    return ctx.require('sama', r'Models are now smarter than people in some important ways', r'evolving so rapidly that it will be hard to write durable guidelines in fixed legislation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
