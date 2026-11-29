import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-agent-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': 'Researchers paired it with a weaker open-weight agent, Qwen 3.8 27B'}


def check(ctx):
    return ctx.require('uk2', r'We used Qwen 3\.8 27B as the agent being monitored', r'(?:open.weight.*Qwen|Qwen.*open.weight)', r'(?:Qwen.*weaker.*GPT-5\.4|GPT-5\.4.*stronger.*Qwen)', note='The pairing alone does not verify relative capability or weight availability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
