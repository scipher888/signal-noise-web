import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-online-speculation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': 'prompting online speculation'}


def check(ctx):
    return ctx.require('gemini', r'In the absence of detailed information on what was stolen, speculation has spread on X and Reddit')


if __name__ == '__main__':
    run_cli(CLAIM, check)
