import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-korpman-monitor-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multi-agent drift', 'quote': 'Korpman warns that play-acted hostility slipped past three monitors in thirteen of twenty tests and threatens recursive model grading'}


def check(ctx):
    return ctx.require('multi', r'by Matthew Korpman', r'misalign.*20 of the conversations in which Mistral models fantasized', r'Thirteen of the 20.*passed all three monitors that read the entire conversation', r'One of the concerns I have.*recursive self-improvement.*grading the answers of the next generation', note='The recursive-grading point is a concern, not an observed outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
