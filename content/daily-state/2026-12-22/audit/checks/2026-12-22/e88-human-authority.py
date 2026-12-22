import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-human-authority', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Constitution', 'quote': 'Tools work best when their subordination to human authority is unambiguous'}


def check(ctx):
    return ctx.need(None, None, 'Normative principle, not a source-verifiable comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
