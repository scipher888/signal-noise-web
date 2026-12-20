import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-korbak-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'Former OpenAI researcher Tomek Korbak said staff were asked to frame findings on GPT-5.6 Sol and GPT-6 Astra more positively'}


def check(ctx):
    return ctx.require('safety', r'Tomek Korbak, a former safety researcher at OpenAI', r'He said safety researchers were asked to frame evidence of GPT-5\.6 Sol.*GPT-6 Astra.*in a more positive light')


if __name__ == '__main__':
    run_cli(CLAIM, check)
