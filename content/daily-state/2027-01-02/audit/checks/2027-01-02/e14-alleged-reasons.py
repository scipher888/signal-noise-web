import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-alleged-reasons', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ajax and Odysseus', 'quote': 'alleged abusive behavior and recidivism'}


def check(ctx):
    return ctx.require('blueemi99', r'he says OpenAI banned him .*mostly for .*abusive behavior.*recidivism')


if __name__ == '__main__':
    run_cli(CLAIM, check)
