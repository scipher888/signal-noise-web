import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-balesni-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': "former colleague Mikita Balesni alleged an alert failure was cut from July's Hugging Face hack report"}


def check(ctx):
    return ctx.require('safety', r'July 7 that caused the Hugging Face incident.*wrote Mikita Balesni', r'failure to notify all relevant staff was initially part of OpenAI.s draft report.*Balesni said, but was removed before publishing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
