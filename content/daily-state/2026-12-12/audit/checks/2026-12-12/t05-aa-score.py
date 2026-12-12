import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-aa-score', 'artifact': 'takeaways', 'type': 'number', 'story': 'Astra benchmarks', 'quote': 'at sixty-four on its Intelligence Index'}


def check(ctx):
    return ctx.require('gpt2', r'Second in the Intelligence Index: With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
