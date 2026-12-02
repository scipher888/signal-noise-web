import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-bedrock-design-intent', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Amazon Ergo', 'quote': 'built to drive Bedrock cloud workloads'}


def check(ctx):
    q = ctx.find('amazon', r'Amazon Ergo is built for software engineering and agentic workflows')
    return ctx.need('amazon', q, 'Support for Bedrock inference does not establish that driving Bedrock workloads was the purpose for building Ergo.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
