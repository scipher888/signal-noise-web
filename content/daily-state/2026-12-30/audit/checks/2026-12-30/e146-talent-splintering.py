import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e146-talent-splintering', 'artifact': 'episode', 'type': 'opinion', 'story': 'Discovery Loop', 'quote': 'frontier talent splintering into specialized automation labs while foundation models become everyday utility plumbing'}


def check(ctx):
    return ctx.need('jeff', ctx.find('jeff', r'initial focus on automating ML research, ML engineering, and chip design'), 'A single career move does not establish an industry trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
