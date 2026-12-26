import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-ground-truth', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': 'Once a tool quietly edits inputs without logging a diff or raising an error, researchers lose ground truth and chase phantom results'}


def check(ctx):
    return ctx.need(None, None, 'Editorial generalization; the sources do not establish the stated universal consequence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
