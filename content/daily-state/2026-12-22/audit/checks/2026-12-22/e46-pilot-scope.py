import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-pilot-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Research telemetry', 'quote': 'a fourteen-day pilot speed limit barring a new internal model from capabilities work while permitting safety testing'}


def check(ctx):
    return ctx.require('anthropicai', r'We recently piloted a speed limit on AI self-improvement', r'For 14 days, a new internal frontier model could be used for safety and other work, but not for building more capable models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
