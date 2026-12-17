import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-access', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini Titanium launch', 'quote': 'gated Gemini Titanium cybersecurity model'}


def check(ctx):
    return ctx.require('gemini', r'Gemini Titanium is our frontier cybersecurity model', r'Titanium is available to approved partners')


if __name__ == '__main__':
    run_cli(CLAIM, check)
