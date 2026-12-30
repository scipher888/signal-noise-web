import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-offensive-thresholds', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind intrusion', 'quote': 'it breaks down on offensive cyber thresholds where a single leaked checkpoint stays dangerous permanently'}


def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'The Google model weights that were stolen.*decline in value every day'), 'The editorial prediction about permanent risk is not adjudicable by source matching.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
