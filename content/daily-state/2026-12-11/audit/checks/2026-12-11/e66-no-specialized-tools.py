import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-no-specialized-tools', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'without legacy tools like RELION and Coot'}


def check(ctx):
    return ctx.require('openai', r'Astra did not rely on specialized tools such as RELION or Coot to succeed on CryoAnalysisBench')


if __name__ == '__main__':
    run_cli(CLAIM, check)
