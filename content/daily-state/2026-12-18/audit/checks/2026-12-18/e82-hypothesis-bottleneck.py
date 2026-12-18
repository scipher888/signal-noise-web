import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-hypothesis-bottleneck', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Conjectures', 'quote': 'Scientific breakthroughs are notoriously bottlenecked by hypothesis selection'}


def check(ctx):
    return ctx.need(None, None, 'Broad causal generalization; the sources do not measure this bottleneck.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
