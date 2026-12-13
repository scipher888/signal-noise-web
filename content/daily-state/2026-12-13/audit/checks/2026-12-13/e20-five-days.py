import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-five-days', 'artifact': 'episode', 'type': 'number', 'story': 'AI math manuscripts', 'quote': 'Five days later'}


def check(ctx):
    return ctx.require('luminabench', r'5 days ago an Anthropic researcher announced Claude had solved those problems')


if __name__ == '__main__':
    run_cli(CLAIM, check)
