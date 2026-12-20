import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-amodei-document', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': "CEO Dario Amodei writing internally that Opus 4's security used bobby pins and duct tape and was interpreted to be easier to meet"}


def check(ctx):
    return ctx.require('safety', r'Anthropic CEO Dario Amodei wrote in an internal document.*Opus 4.s release.*bobby pins and duct tape', r'He also wrote the safety standard was interpreted "in the direction of easier to meet', note='The interpretation applies to the standard; the tape phrase is figurative.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
