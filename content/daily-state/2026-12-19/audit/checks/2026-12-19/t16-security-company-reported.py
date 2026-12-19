import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-security-company-reported', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini Helium launch', 'quote': 'several security claims remain company-reported'}


def check(ctx):
    return ctx.require('gemini', r'In internal evaluations, Helium tried to work around restrictions', r'In our internal coding deployments, Helium.s per-call confirmed-alert rate')


if __name__ == '__main__':
    run_cli(CLAIM, check)
