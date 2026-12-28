import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-riemann-preview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Riemann eight K and Qwen', 'quote': "a verified Lean dataset called Riemann eight K boosting Qwen's math scores"}


def check(ctx):
    return ctx.require('riemann', r'Riemann-8K: 8,058 verified Lean proof demonstrations', r'After fine-tuning on Riemann-8K, Qwen3\.8-27B solves more problems in one attempt than the original model does in four')


if __name__ == '__main__':
    run_cli(CLAIM, check)
