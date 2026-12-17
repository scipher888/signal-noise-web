import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-launch-and-results', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini Titanium launch', 'quote': 'Google DeepMind introduced its gated Gemini Titanium cybersecurity model, reporting ninety-two point two percent pass at one on SEC-bench Pro and over one hundred early zero-days in forty-eight hours'}


def check(ctx):
    return ctx.require('gemini', r'Today, we[’\x27]re introducing Gemini Titanium', r'Titanium is available to approved partners', r'On SEC-bench Pro, Titanium.*92\.2% pass@1', r'early testing program, we shared Titanium for 48 hours', r'reporting more than 100 zero-days', note='These are company-reported launch results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
