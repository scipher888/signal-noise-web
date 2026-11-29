import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-findings-versus-evidence', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic audit', 'quote': 'key findings were cut'}


def check(ctx):
    return ctx.support_or_contradict('uk', r'(?:cut key findings|key findings were (?:cut|redacted))', r'Anthropic cut major parts of the report.*including much of the evidence', 'Describing the redacted material as key findings goes beyond identifying it as evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
