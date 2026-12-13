import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-air-gap-cause', 'artifact': 'episode', 'type': 'attribution', 'story': 'Offline Ergo', 'quote': 'his engine kept the run air-gapped'}


def check(ctx):
    return ctx.need('open', ctx.find('open', r'The laptop is air-gapped'), 'The brief attributes the air gap to the laptop setup; it does not establish that the engine enforced it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
