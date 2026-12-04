import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-validation-compliance', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'requiring local validation and builder-managed compliance'}


def check(ctx):
    q = ctx.find('medgemma', r'not intended to be used without appropriate validation, adaptation and/or making meaningful modification by developers for their specific use case')
    return ctx.need('medgemma', q, 'Use-case validation is explicit; verify the scope and allocation of compliance duties for the intended jurisdiction and application.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
