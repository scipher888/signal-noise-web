import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-times-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'a New York Times report that SpaceX used Claude to train Grok'}


def check(ctx):
    return ctx.require('spacex', r'according to a new report from The New York Times', r'SpaceX engineers had been secretly using Anthropic’s AI models to train Grok', r'Tesla lost access to Claude after SpaceX used it to train Grok: report')


if __name__ == '__main__':
    run_cli(CLAIM, check)
