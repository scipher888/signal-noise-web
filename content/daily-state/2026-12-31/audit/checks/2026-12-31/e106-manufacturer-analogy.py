import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-manufacturer-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok distillation', 'quote': "Like a manufacturer caught reverse-engineering its biggest customer's engine while steering its own mechanics toward an unfinished prototype, that entanglement creates self-inflicted damage"}


def check(ctx):
    return ctx.need(None, None, 'Rhetorical analogy and judgment, not a literal factual comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
