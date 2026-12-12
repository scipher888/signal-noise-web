import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-math-gain', 'artifact': 'episode', 'type': 'number', 'story': 'Persistent mode', 'quote': 'that lifted scores on once-open math research problems from sixty-seven point three percent to seventy-eight point five percent'}


def check(ctx):
    return ctx.require('gpt', r'Given up to 24 hours per problem, GPT[-‑]6\.3 Astra in persistent mode scored 78\.5% on a set of difficult mathematical research problems that were open when first posed, up from 67\.3% at max effort')


if __name__ == '__main__':
    run_cli(CLAIM, check)
