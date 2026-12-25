import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e175-washington-visibility', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia pivot', 'quote': 'giving Washington lifecycle visibility'}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'to share information with the US government on end-use concerns'), 'Intended information sharing does not establish government access to lifecycle monitoring.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
