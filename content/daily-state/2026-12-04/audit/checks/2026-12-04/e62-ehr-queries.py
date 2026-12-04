import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-ehr-queries', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'Applications built on MedGemma 2 write SQL and FHIR queries to inspect electronic health records'}


def check(ctx):
    return ctx.require('medgemma', r'MedGemma 2 can generate SQL and FHIR .*queries to retrieve and reason over a patient.s longitudinal history', r'adapted into applications that identify when more information is needed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
