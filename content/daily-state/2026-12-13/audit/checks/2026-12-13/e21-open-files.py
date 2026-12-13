import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-open-files', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'OpenAI published its own manuscripts and Lean files openly'}


def check(ctx):
    return ctx.require('luminabench', r'OpenAI just silently dropped full proofs and Lean 4 files.*publicly on GitHub', r'OpenAI just uploaded all 12 full manuscripts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
