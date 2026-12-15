import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-skydive-rollout', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Skydive rollout', 'quote': 'OpenAI rolled out Skydive real-time voice-and-video computer control in ChatGPT for macOS'}


def check(ctx):
    return ctx.require('openai', r'rolling out Skydive today in the ChatGPT desktop app for macOS', r'stream real-time audio and images to the model', r'Skydive instead sends a live video feed of the entire desktop')


if __name__ == '__main__':
    run_cli(CLAIM, check)
