import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-bedrock-standard-throughput', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'On Bedrock, Ergo runs at over four hundred tokens per second'}


def check(ctx):
    return ctx.support_or_contradict('amazon', r'Amazon Ergo generates (?:over|more than) 400 output tokens per second on Amazon Bedrock', r'Amazon Ergo generates 400 output tokens per second on Amazon Bedrock', 'AWS states 400 output tokens per second, not over 400, for standard service.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
