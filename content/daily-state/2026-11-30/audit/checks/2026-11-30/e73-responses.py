import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-responses', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': 'Responses mode invokes your configured backend model inside QwenCloud'}


def check(ctx):
    return ctx.require('qwen', r'In Responses mode, the service invokes the background reasoning model based on the specified configuration', r'Qwen-Audio-3\.1-Live - QwenCloud')


if __name__ == '__main__':
    run_cli(CLAIM, check)
