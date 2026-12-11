import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-asad-founder', 'artifact': 'episode', 'type': 'attribution', 'story': 'Model Seven evaluation', 'quote': 'summarized on X by external testing founder Asad'}


def check(ctx):
    q = ctx.find('asad0801', r'External X author; affiliation not independently verified')
    return ctx.need('asad0801', q, 'The X summary is present, but founder status is not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
