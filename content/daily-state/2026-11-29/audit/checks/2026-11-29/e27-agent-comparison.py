import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-agent-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'AISI monitor study', 'quote': 'a weaker open-weight agent, Qwen 3.8 27B'}


def check(ctx):
    return ctx.require('uk2', r'Qwen 3\.8 27B as the agent', r'(?:open.weight.*Qwen|Qwen.*open.weight)', r'(?:Qwen.*weaker.*GPT-5\.4|GPT-5\.4.*stronger.*Qwen)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
