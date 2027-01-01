import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e153-telemetry-invariants', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI telemetry', 'quote': 'telemetry pipelines need strict invariants at the exit boundary rather than relying on every frontend menu to check a flag'}


def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'Disabling analytics should establish an invariant at the data egress boundary'), 'Design recommendation, not a measured finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
