import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-two-tier', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'OpenAI Voyager', 'quote': 'two-tier enterprise gating'}


def check(ctx):
    return ctx.need('dummerspast39', ctx.find('dummerspast39', r'Megacorps get the real models.{0,100}watered-down consumer versions'), 'Interpretive label for the access policy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
