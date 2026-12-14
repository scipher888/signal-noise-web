import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e139-scaffolding-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra usage limits', 'quote': 'inspectable scaffolding beats slow manual workflows'}


def check(ctx):
    return ctx.need(None, None, 'No task, outcome metric or comparative evidence is specified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
