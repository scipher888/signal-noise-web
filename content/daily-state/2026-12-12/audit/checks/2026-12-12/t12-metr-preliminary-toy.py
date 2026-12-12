import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-metr-preliminary-toy', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR case studies', 'quote': 'preliminary toy adversarial case studies'}


def check(ctx):
    return ctx.require('metr', r'we present observations from three preliminary case studies of agents in adversarial scenarios', r'these toy settings can provide some suggestive evidence')


if __name__ == '__main__':
    run_cli(CLAIM, check)
