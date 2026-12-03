import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-rare-agreement', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Industry warning', 'quote': 'Eight fierce rivals rarely agree on a single sentence'}


def check(ctx):
    return ctx.need('voxyz_ai', ctx.find('voxyz_ai', r'8 companies that never agree on anything'), 'A rhetorical characterization does not establish historical frequency.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
