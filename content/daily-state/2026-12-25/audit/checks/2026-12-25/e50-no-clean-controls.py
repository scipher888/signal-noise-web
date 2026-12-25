import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-no-clean-controls', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'the offline Practo test lacked clean control orders'}


def check(ctx):
    return ctx.require('gemini4', r'Practo’s prescribing test lacked clean-order negative controls', r'Practo, which operates outpatient EHR and digital prescribing tools in India, ran an offline evaluation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
