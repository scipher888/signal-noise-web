import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-hallucination-baselines', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra hallucinations', 'quote': 'worse than both GPT-6.2 Astra and Fable 5.2 at fifty-nine percent'}


def check(ctx):
    return ctx.require('gpt2', r'AA-Omniscience hallucination rate rises 5 points to 64%, above GPT-6\.2 Astra and Claude Fable 5\.2 \(59%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
