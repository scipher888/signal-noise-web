import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e148-industrial-infrastructure', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closing assessment', 'quote': 'frontier AI now runs on industrial infrastructure'}


def check(ctx):
    return ctx.need('jeff', ctx.find('jeff', r'Pathways for large-scale multi-pod AI orchestration'), 'An example of large-scale infrastructure does not settle the general claim or define industrial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
