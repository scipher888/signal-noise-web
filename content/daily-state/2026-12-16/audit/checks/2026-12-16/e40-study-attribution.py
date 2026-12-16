import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-study-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent scaling', 'quote': 'the Anthropic Institute released an eight-month telemetry study'}


def check(ctx):
    return ctx.require('anthropic', r'Team\s*The Anthropic Institute', r'What eight months of agents at work tells us', r'we sampled agent sessions from each month between March and October')


if __name__ == '__main__':
    run_cli(CLAIM, check)
