import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-local-checks-unverified', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'those local checks remain unverified in primary records'}


def check(ctx):
    return ctx.require('kimmonismus', r'local network inspection; not independently verified in fetched primaries', note='The explicit note covers this inspection; gocacheme is also a local X report, not a primary company confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
