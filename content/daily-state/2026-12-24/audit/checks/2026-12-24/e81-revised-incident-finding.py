import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-revised-incident-finding', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'Revising its preliminary report, OpenAI found no malicious evasion or autonomous containment breach'}


def check(ctx):
    return ctx.require('openai22', r'How our understanding has evolved since the preliminary report', r'did not find any sign of malicious agent activity', r'no indication that EIM-1 independently bypassed containment', note='An evidentiary finding, not proof that evasion was impossible.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
