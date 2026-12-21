import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-repair-versus-reasoning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Weight-space programming', 'quote': 'the study warns against confusing surface tag repair with deeper reasoning gains'}


def check(ctx):
    return ctx.require('weight', r'disentangle recovering unparsed correct answers from genuine content improvements', r'WSP functions as a format and termination repair rather than a substitute for GRPO')


if __name__ == '__main__':
    run_cli(CLAIM, check)
