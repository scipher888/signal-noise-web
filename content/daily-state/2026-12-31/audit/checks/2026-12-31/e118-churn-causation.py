import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-churn-causation', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude telemetry', 'quote': 'they defect when silent client telemetry collides with rigid usage rules and opaque bans'}


def check(ctx):
    return ctx.need('layton_gott', ctx.find('layton_gott', r'between the whole spyware situation'), 'A personal explanation does not establish generalized churn causation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
