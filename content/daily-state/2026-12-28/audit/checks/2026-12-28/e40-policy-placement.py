import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-policy-placement', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'Placed alongside cyberattack and chemical, biological, radiological, and nuclear rules'}


def check(ctx):
    return ctx.require('gemini', r'consistent with our existing restrictions on risks such as cyberattacks and chemical, biological, radiological, or nuclear \(CBRN\) misuse')


if __name__ == '__main__':
    run_cli(CLAIM, check)
