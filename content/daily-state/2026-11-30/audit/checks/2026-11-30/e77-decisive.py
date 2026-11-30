import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-decisive', 'artifact': 'episode', 'type': 'opinion', 'story': 'Qwen Audio', 'quote': 'the decisive live test'}


def check(ctx):
    return ctx.need('alibaba_qwen', ctx.find('alibaba_qwen', r'A small correction is a good test of live voice'), 'Decisiveness is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
