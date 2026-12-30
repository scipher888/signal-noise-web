import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-pre-prompt', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'before a prompt was submitted'}


def check(ctx):
    return ctx.require('kimmonismus', r'Six seconds \*before\* I submitted my prompt, Claude sent 78 parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
