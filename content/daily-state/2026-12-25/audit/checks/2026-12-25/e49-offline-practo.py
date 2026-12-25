import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-offline-practo', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'offline Practo test'}


def check(ctx):
    return ctx.require('gemini4', r'Practo, which operates outpatient EHR and digital prescribing tools in India, ran an offline evaluation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
