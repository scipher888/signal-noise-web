import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-aa-relative-rank', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Astra benchmarks', 'quote': 'GPT-6.3 Astra one point behind Claude Fable 5.2'}


def check(ctx):
    return ctx.require('gpt2', r'GPT-6\.3 Astra is the #2 model in the Artificial Analysis Intelligence Index, 1 point behind Claude Fable 5\.2')


if __name__ == '__main__':
    run_cli(CLAIM, check)
