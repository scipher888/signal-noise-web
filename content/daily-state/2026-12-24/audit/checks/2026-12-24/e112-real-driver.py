import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-real-driver', 'artifact': 'episode', 'type': 'opinion', 'story': 'EIM-1 retrospective', 'quote': 'Séb Krier identifies the real driver'}


def check(ctx):
    return ctx.need('sebkrier', ctx.find('sebkrier', r'harness design and system prompts were a first order confounder'), 'The post offers an interpretation, not proof of a single driver.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
