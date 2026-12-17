import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-introduction', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini Titanium launch', 'quote': 'Google DeepMind introduced its gated Gemini Titanium cybersecurity model'}


def check(ctx):
    return ctx.require('framing', r'Google DeepMind launches Gemini Titanium frontier cybersecurity model with gated Fairwind Beacon access')


if __name__ == '__main__':
    run_cli(CLAIM, check)
