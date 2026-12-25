import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-medical-debate', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': "Google DeepMind's December twenty-third medical preprint is driving debate on X"}


def check(ctx):
    q = ctx.find('kimmonismus', r'Google DeepMind just released its Gemini 4 medicine report')
    return ctx.need('kimmonismus', q, 'A post discussing the report does not establish that it drove a debate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
