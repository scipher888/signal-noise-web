import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/'
ALLOWED = ['https://github.com/LayoutXML/Umber-Finch-check', 'https://huggingface.co/nvidia', 'https://officechai.com/ai/anthropic-used-foldseek-to-find-patent-pending-dna-enzymes-but-its-co-creator-martin-steinegger-says-claude-now-blocks-his-research/', 'https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude', 'https://thenextweb.com/news/geoffrey-hinton-ai-chernobyl-2027-open-weights-ban', 'https://www.fredgao.com/p/inside-the-mind-of-a-deepseek-engineer', 'https://x.com/AestherML/status/2137544755789656129', 'https://x.com/Gegam245074/status/2137604148497404335', 'https://x.com/GergelyOrosz/status/2137549661879583176', 'https://x.com/KCapitalx/status/2137564710488699191', 'https://x.com/LuminaBench/status/2137644519239696658', 'https://x.com/choblin29/status/2137609078973083983', 'https://x.com/cybernetic_sol/status/2137682495491781117', 'https://x.com/ezradulis/status/2137547828872261738', 'https://x.com/hugh_mungus_irl/status/2137622416960766364', 'https://x.com/natolambert/status/2137557746203709581', 'https://x.com/ramez/status/2137684612642218135', 'https://x.com/swyx/status/2137692204474978510', 'https://x.com/unusual_whales/status/2137638968661340487']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
