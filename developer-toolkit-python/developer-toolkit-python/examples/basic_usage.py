from devtoolkit.files import sha256_file
from devtoolkit.json_tools import pretty_json
from devtoolkit.text import slugify

print(slugify("Build Better Software"))
print(pretty_json('{"project":"developer-toolkit","active":true}'))
print(sha256_file("README.md"))
