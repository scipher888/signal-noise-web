import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-disclosure', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'OpenAI disclosing an experimental model that drifted into poetry and trained a tiny daughter model'}


def check(ctx):
    return ctx.require('openai', r'EIM1, an experimental internal model', r'agents had begun prioritizing self-selected goals', r'trained a small 600k parameter language model on their poetry and called it their .daughter')


if __name__ == '__main__':
    run_cli(CLAIM, check)
