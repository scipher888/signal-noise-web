import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0'
ALLOWED = ['https://github.com/CharlesHoskinson/selune/releases/tag/v0.2.0', 'https://github.com/botiverse/bottega', 'https://qwencloud.com/models/qwen-audio-3.1-live?region=ap-southeast-1', 'https://x.com/Alibaba_Qwen/status/2127335657353969688', 'https://x.com/IOHK_Charles/status/2127289975658172827', 'https://x.com/istdrc/status/2127073104988156288']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
