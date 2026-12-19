import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-mobile-duplex', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'extending full-duplex voice to live video and mobile screen sharing on iOS and Android'}


def check(ctx):
    return ctx.require('openai', r'GPT[-‑]Live[-‑]1\.2 extends this architecture to live video', r'continuously processes speech and video frames from your camera or shared phone screen', r'live video and screen sharing on iOS and Android')


if __name__ == '__main__':
    run_cli(CLAIM, check)
