import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-relative-capabilities', 'artifact': 'episode', 'type': 'comparison', 'story': 'AISI monitor study', 'quote': 'Qwen 3.8 27B is much weaker than GPT-5.4'}


def check(ctx):
    return ctx.require('uk2', r'(?:Qwen 3\.8 27B.*(?:much|substantially) weaker.*GPT-5\.4|GPT-5\.4.*(?:much|substantially) stronger.*Qwen 3\.8 27B)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
