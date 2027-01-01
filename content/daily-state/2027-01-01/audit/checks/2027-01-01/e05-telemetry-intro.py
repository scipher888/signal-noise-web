import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-telemetry-intro', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': "OpenAI's desktop telemetry bug uploading local Git diffs"}


def check(ctx):
    return ctx.require('spacexsi2', r'OpenAI Codex Git-diff telemetry bug:.*desktop app uploaded local secrets.*confirmed a real bug')


if __name__ == '__main__':
    run_cli(CLAIM, check)
