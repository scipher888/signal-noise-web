import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-spend-and-pilot', 'artifact': 'episode', 'type': 'attribution', 'story': 'Research telemetry', 'quote': 'Anthropic reporting a one-hundred-times surge in researcher agent spend alongside a fourteen-day self-improvement pause'}


def check(ctx):
    q = ctx.find('anthropicai', r'For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models')
    if q:
        return ctx.fail('anthropicai', q, 'The pause applied to use of one new model for capabilities work, not to self-improvement generally.')
    return ctx.need('anthropicai', None, 'Verify the scope and duration of the pilot.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
