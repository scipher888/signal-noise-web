import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e139-user-control', 'artifact': 'episode', 'type': 'opinion', 'story': 'Conclusion', 'quote': 'What separates lasting tools from passing hype is whether users actually control the pipe, the logs, and the terms around their work'}


def check(ctx):
    return ctx.need(None, None, 'Editorial prediction about what makes tools last.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
