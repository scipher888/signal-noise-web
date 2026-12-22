import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-review-capacity', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Research telemetry', 'quote': 'humans reviewing fuzzier goals cannot verify every line agents write'}


def check(ctx):
    q = ctx.find('anthropic222', r'we also need ways to oversee it that don.t rely on humans reading every line of code')
    return ctx.need('anthropic222', q, 'The source calls for scalable oversight but does not measure line-by-line review capacity on fuzzy work.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
