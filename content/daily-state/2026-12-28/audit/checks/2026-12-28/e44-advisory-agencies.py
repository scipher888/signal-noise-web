import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-advisory-agencies', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'DeepMind cited a December second NSA, CISA, and ONCD advisory'}


def check(ctx):
    return ctx.require('gemini', r'a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director')


if __name__ == '__main__':
    run_cli(CLAIM, check)
