import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-academic-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Riemann eight K and Qwen', 'quote': 'documents a standard academic release with no leak or solved Riemann zeros'}


def check(ctx):
    return ctx.require('riemann', r'We have released both resources on HuggingFace alongside the paper', r'exercises drawn from 4,139 intermediate theorems in a Lean formalization', note='Describes what the repository documents, not proof that no leak occurred elsewhere.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
