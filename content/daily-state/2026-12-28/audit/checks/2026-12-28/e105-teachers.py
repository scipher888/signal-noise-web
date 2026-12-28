import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-teachers', 'artifact': 'episode', 'type': 'attribution', 'story': 'Riemann eight K and Qwen', 'quote': 'using DeepSeek V4.1 Flash, HY4 models, and MiMo V2.6 Pro as teachers'}


def check(ctx):
    return ctx.require('riemann', r'DeepSeek V4\.1 Flash, HY4 Flash, HY4 Standard, and MiMo V2\.6 Pro receive the same prompts used for training', r'Each demonstration pairs a teacher model.s reasoning with a formal solution checked by Lean')


if __name__ == '__main__':
    run_cli(CLAIM, check)
