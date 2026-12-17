import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-expansion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Titanium', 'quote': 'Google plans broader access via CodeMender and Wiz'}


def check(ctx):
    return ctx.require('gemini', r'Wiz Red Agent: Titanium will also power Wiz', r'expanding access to Titanium through agents like CodeMender and Red Agent beyond the Fairwind Beacon tier')


if __name__ == '__main__':
    run_cli(CLAIM, check)
