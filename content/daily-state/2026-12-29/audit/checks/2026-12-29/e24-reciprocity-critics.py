import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-reciprocity-critics', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'Critics argue using open academic tools for patentable work while blocking scientists breaks reciprocity.'}


def check(ctx):
    q = ctx.find('steinegger', r'His complaint is about reciprocity')
    return ctx.need('steinegger', q, 'The report attributes the reciprocity complaint to Steinegger; other patent criticism is not necessarily the same argument.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
