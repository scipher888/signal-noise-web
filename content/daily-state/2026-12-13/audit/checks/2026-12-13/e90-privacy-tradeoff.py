import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-privacy-tradeoff', 'artifact': 'episode', 'type': 'opinion', 'story': 'Offline Ergo', 'quote': 'for privileged legal review or off-grid use with a solar panel, keeping data in the room changes the tradeoff'}


def check(ctx):
    return ctx.need('open', ctx.find('open', r'Client facts, strategy and privileged documents, reviewed by a frontier-class\s+model without being uploaded'), 'The use cases are described; the value of the tradeoff is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
