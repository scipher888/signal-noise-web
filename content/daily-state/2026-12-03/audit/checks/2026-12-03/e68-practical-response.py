import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-practical-response', 'artifact': 'episode', 'type': 'opinion', 'story': 'Vox audit prompt', 'quote': 'the response was immediate and practical'}


def check(ctx):
    return ctx.need('voxyz_ai', ctx.find('voxyz_ai', r'Paste this into Claude Code'), 'Practicality is subjective and the excerpt does not establish elapsed time.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
