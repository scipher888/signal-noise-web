import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-local-data', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'the open weights let clinics keep data local'}


def check(ctx):
    return ctx.require('medgemma', r'Because MedGemma is open, developers can adapt it into applications on their own infrastructure, right where patient data is processed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
