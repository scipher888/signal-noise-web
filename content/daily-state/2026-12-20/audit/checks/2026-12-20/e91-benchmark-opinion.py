import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-benchmark-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'API costs and quotas', 'quote': 'benchmarks remain imperfect'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Benchmarks are also a notoriously sloppy way'), 'The source expresses an assessment, not a deterministic benchmark-quality result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
