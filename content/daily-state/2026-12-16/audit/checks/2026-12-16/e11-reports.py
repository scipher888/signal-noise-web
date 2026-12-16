import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-reports', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': "Anthropic's report, which includes Meta's findings alongside a separate OpenAI report"}


def check(ctx):
    return ctx.require('russia', r'includes a section contributed by Meta', r'OpenAI has published its own report detailing the activity it found and disrupted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
