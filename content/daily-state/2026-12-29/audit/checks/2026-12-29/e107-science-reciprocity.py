import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-science-reciprocity', 'artifact': 'episode', 'type': 'opinion', 'story': 'Foldseek and Claude', 'quote': 'science runs on reciprocity'}


def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'His complaint is about reciprocity'), 'Normative generalization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
