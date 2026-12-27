import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-laptop-coding-cutoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed AI', 'quote': 'once forty-billion-parameter local models handle real coding loops on a laptop'}


def check(ctx):
    return ctx.support_or_contradict('open', r'ran.*coding agent task.*40-billion-parameter models \(exactly 40 billion\)', r'top-scoring under-40-billion models.*ran a short.*coding agent task on a 48GB MacBook Pro', 'The tested models were under 40 billion parameters, not models with 40 billion parameters; the task was a limited local test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
