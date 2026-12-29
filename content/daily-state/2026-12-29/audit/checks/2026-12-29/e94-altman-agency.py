import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-altman-agency', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'Sam Altman backing a federal AI agency'}


def check(ctx):
    return ctx.require('snowden', r'OpenAI chief executive Sam Altman called for a federal AI agency')


if __name__ == '__main__':
    run_cli(CLAIM, check)
