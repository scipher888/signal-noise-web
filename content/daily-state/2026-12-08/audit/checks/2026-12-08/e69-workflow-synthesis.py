import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-workflow-synthesis', 'artifact': 'episode', 'type': 'opinion', 'story': 'Workflow takeaway', 'quote': 'Real gains arrive when you reshape the workflow around what the tool struggles with, whether that means tackling non-coding bottlenecks in research or stripping away server ports and batch limits in software'}


def check(ctx):
    return ctx.need('cohere2', ctx.find('cohere2', r'up to a cap of 20 seconds'), 'Editorial synthesis; the transcription workaround still uses capped clips and does not remove batch processing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
