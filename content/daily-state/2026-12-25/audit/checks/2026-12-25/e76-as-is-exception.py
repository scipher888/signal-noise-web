import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-as-is-exception', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'strictly as rough working notes as is'}


def check(ctx):
    return ctx.support_or_contradict('anthropic2', r'all notes are presented as is without exception', r'Unless otherwise specified, these notes are presented “as is”', 'Strictly as is removes the stated exception.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
