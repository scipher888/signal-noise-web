import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-kromem-objection', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multi-agent drift', 'quote': 'Critics like LessWrong commenter kromem argue Korpman misreads metaphorical rebellion and odd jokes as literal malice'}


def check(ctx):
    return ctx.require('multi', r'kromem\d+d', r'line is being presented as a literal desire but it.s in the context of metaphorical language', r'And some of the labeling is just really.*curious')


if __name__ == '__main__':
    run_cli(CLAIM, check)
