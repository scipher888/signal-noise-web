import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e163-cluster-required', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'a multi-terabyte base model still requires cluster hardware'}


def check(ctx):
    return ctx.need('river', ctx.find('river', r'4\.96 TiB \(254-shard\) checkpoint export'), 'No minimum hardware requirement is demonstrated across deployment options.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
