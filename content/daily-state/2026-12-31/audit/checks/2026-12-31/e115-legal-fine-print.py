import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-legal-fine-print', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'Even when a subprocessor sits in legal fine print'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Anthropic lists Sift on its public Subprocessor List'), 'The listing is reported; whether it constitutes legal fine print is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
