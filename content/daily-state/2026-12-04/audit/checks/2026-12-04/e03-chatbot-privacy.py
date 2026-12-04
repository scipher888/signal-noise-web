import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-chatbot-privacy', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Opening', 'quote': 'standard chatbots struggle to query a fragmented patient database or run a verified clinical formula without exposing private records'}


def check(ctx):
    return ctx.need('medgemma', ctx.find('medgemma', r'AI systems need to reference a patient.s evolving history'), 'No comparative evidence for standard chatbots or the stated privacy limitation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
