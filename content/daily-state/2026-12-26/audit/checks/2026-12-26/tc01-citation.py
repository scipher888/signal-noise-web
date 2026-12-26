import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/'
ALLOWED = ['https://gizmodo.com/serious-warning-stanford-researcher-claims-claudes-misguided-biosafety-concerns-undermined-legitimate-work-2000856745', 'https://huggingface.co/inclusionAI/Ling-3.3-flash', 'https://metr.org/blog/2026-12-22-anthropic-control-assessment/', 'https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/', 'https://thezvi.substack.com/p/metr-at-anthropic-the-control-report', 'https://worlds.strangeloopcanon.com', 'https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms', 'https://x.com/0x0SojalSec/status/2136565670867501501', 'https://x.com/DeryaTR_/status/2136461229095075903', 'https://x.com/MeeraDecodes/status/2136791935239201093', 'https://x.com/TheZvi/status/2136456725234335885', 'https://x.com/aryansondharva/status/2136793170323349910', 'https://x.com/krishnanrohit/status/2136523903166263441', 'https://x.com/krishnanrohit/status/2136589635749040258', 'https://x.com/milesdeutscher/status/2136447120899276930', 'https://x.com/natolambert/status/2136511994127937612', 'https://x.com/tszzl/status/2136680967553405250']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
