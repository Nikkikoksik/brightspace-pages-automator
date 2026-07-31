import timeit
import re
from typing import List

def _find_moodle_links_old(html: str) -> List[str]:
    urls = re.findall(r'https?://moodle\.okanagan\.bc\.ca[^\s"\'<>]*', html)
    return list(dict.fromkeys(urls))

def _find_moodle_links_new(html: str) -> List[str]:
    urls = re.findall(r'https?://moodle\.okanagan\.bc\.ca[^\s"\'<>]*', html)
    return list(set(urls))

# generate a larger html payload
html = """
<p>Some text</p>
<a href="https://moodle.okanagan.bc.ca/course/view.php?id=123">Moodle Link 1</a>
<p>More text</p>
<a href="https://moodle.okanagan.bc.ca/course/view.php?id=456">Moodle Link 2</a>
<a href="https://moodle.okanagan.bc.ca/course/view.php?id=123">Moodle Link 1</a>
<p>Duplicate links ahead</p>
<a href="https://moodle.okanagan.bc.ca/course/view.php?id=123">Moodle Link 1</a>
""" * 1000

print("Old implementation (dict.fromkeys):")
old_time = timeit.timeit(lambda: _find_moodle_links_old(html), number=100)
print(old_time)

print("New implementation (set):")
new_time = timeit.timeit(lambda: _find_moodle_links_new(html), number=100)
print(new_time)

if old_time > 0:
    improvement = (old_time - new_time) / old_time * 100
    print(f"Improvement: {improvement:.2f}%")
